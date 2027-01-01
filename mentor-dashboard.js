import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const config = window.PORTAL_CONFIG || {};
const notice = document.getElementById("notice");
const workspace = document.getElementById("workspace");
const studentsEl = document.getElementById("students");
const empty = document.getElementById("empty");
const search = document.getElementById("search");
const refreshButton = document.getElementById("refresh");
const filters = [...document.querySelectorAll("[data-filter]")];
let supabase;
let currentUser;
let students = [];
let activeFilter = "all";
const busyIds = new Set();

function showNotice(message, isError = false) {
  notice.textContent = message;
  notice.classList.toggle("error", isError);
  notice.classList.remove("hidden");
}
function statusLabel(status) {
  return ({pending:"Очікує розгляду",approved:"Схвалено",rejected:"Відхилено"})[status] || "Невідомий статус";
}
function dateLabel(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "—" : new Intl.DateTimeFormat("uk-UA",{dateStyle:"medium",timeStyle:"short"}).format(date);
}
function updateCounts() {
  document.getElementById("pending-count").textContent = students.filter(s=>s.approval_status==="pending").length;
  document.getElementById("approved-count").textContent = students.filter(s=>s.approval_status==="approved").length;
  document.getElementById("rejected-count").textContent = students.filter(s=>s.approval_status==="rejected").length;
  document.getElementById("total-count").textContent = students.length;
}
function render() {
  updateCounts();
  const query = search.value.trim().toLocaleLowerCase("uk-UA");
  const visible = students.filter(s =>
    (activeFilter === "all" || s.approval_status === activeFilter) &&
    (!query || [s.display_name || "",s.email || ""].some(value=>value.toLocaleLowerCase("uk-UA").includes(query)))
  );
  studentsEl.replaceChildren();
  empty.classList.toggle("hidden", visible.length !== 0);
  for (const student of visible) {
    const card = document.createElement("article");
    card.className = "student";
    const details = document.createElement("div");
    const name = document.createElement("div");
    name.className = "student-name";
    name.textContent = student.display_name || "Ім’я не вказано";
    const meta = document.createElement("div");
    meta.className = "student-meta";
    meta.textContent = "Реєстрація: " + dateLabel(student.created_at) +
      (student.reviewed_at ? " · Розглянуто: " + dateLabel(student.reviewed_at) : "");
    details.append(name,meta);
    if (student.email) {
      const email = document.createElement("a");
      email.className = "student-email";
      email.href = "mailto:" + student.email;
      email.textContent = student.email;
      details.append(email);
    }
    if (student.rejection_reason) {
      const reason = document.createElement("div");
      reason.className = "student-reason";
      reason.textContent = "Причина відмови: " + student.rejection_reason;
      details.append(reason);
    }
    const actions = document.createElement("div");
    actions.className = "student-actions";
    const badge = document.createElement("span");
    badge.className = "status " + student.approval_status;
    badge.textContent = statusLabel(student.approval_status);
    actions.append(badge);
    if (student.approval_status !== "approved") {
      const approve = document.createElement("button");
      approve.type = "button";
      approve.className = "action approve";
      approve.textContent = "Схвалити";
      approve.disabled = busyIds.has(student.id);
      approve.addEventListener("click",()=>reviewStudent(student.id,"approved",""));
      actions.append(approve);
    }
    if (student.approval_status !== "rejected") {
      const reject = document.createElement("button");
      reject.type = "button";
      reject.className = "action reject";
      reject.textContent = "Відхилити";
      reject.disabled = busyIds.has(student.id);
      reject.addEventListener("click",()=>showRejectForm(card,student));
      actions.append(reject);
    }
    if (student.approval_status !== "pending") {
      const reopen = document.createElement("button");
      reopen.type = "button";
      reopen.className = "action";
      reopen.textContent = "Повернути на розгляд";
      reopen.disabled = busyIds.has(student.id);
      reopen.addEventListener("click",()=>reviewStudent(student.id,"pending",""));
      actions.append(reopen);
    }
    card.append(details,actions);
    studentsEl.append(card);
  }
}
function showRejectForm(card, student) {
  const existing = card.querySelector(".reject-form");
  if (existing) { existing.remove(); return; }
  const form = document.createElement("form");
  form.className = "reject-form";
  const input = document.createElement("input");
  input.type = "text";
  input.maxLength = 500;
  input.required = true;
  input.placeholder = "Коротко вкажи причину відмови";
  input.setAttribute("aria-label","Причина відмови");
  const submit = document.createElement("button");
  submit.type = "submit";
  submit.className = "action reject";
  submit.textContent = "Підтвердити відмову";
  form.append(input,submit);
  form.addEventListener("submit",event=>{
    event.preventDefault();
    const reason = input.value.trim();
    if (!reason) return;
    reviewStudent(student.id,"rejected",reason);
  });
  card.append(form);
  input.focus();
}
async function reviewStudent(id, status, reason) {
  if (busyIds.has(id)) return;
  busyIds.add(id);
  render();
  const reviewed = status === "pending" ? null : new Date().toISOString();
  const {data,error} = await supabase.from("profiles").update({
    approval_status:status,
    rejection_reason:status==="rejected"?reason:null,
    reviewed_at:reviewed,
    reviewed_by:status==="pending"?null:currentUser.id
  }).eq("id",id).eq("role","student")
    .select("id,display_name,email,role,approval_status,created_at,reviewed_at,reviewed_by,rejection_reason")
    .maybeSingle();
  busyIds.delete(id);
  if (error) {
    showNotice("Не вдалося зберегти рішення: "+error.message,true);
    render();
    return;
  }
  if (!data) {
    showNotice("Запис не оновлено. Перевір права доступу або онови список.",true);
    await loadStudents();
    return;
  }
  const index = students.findIndex(s=>s.id===id);
  if (index>=0) students[index]=data;
  const messages = {
    approved:"Заявку схвалено. Доступ до матеріалів активовано.",
    rejected:"Заявку відхилено. Причину збережено.",
    pending:"Заявку повернуто на повторний розгляд. Доступ до матеріалів призупинено."
  };
  showNotice(messages[status]);
  render();
}
async function loadStudents() {
  refreshButton.disabled = true;
  showNotice("Завантажуємо список студентів…");
  const {data,error} = await supabase.from("profiles")
    .select("id,display_name,email,role,approval_status,created_at,reviewed_at,reviewed_by,rejection_reason")
    .eq("role","student")
    .order("created_at",{ascending:false});
  refreshButton.disabled = false;
  if (error) {
    showNotice("Не вдалося завантажити заявки: "+error.message,true);
    return;
  }
  students = data || [];
  workspace.classList.remove("hidden");
  notice.classList.add("hidden");
  render();
}
async function init() {
  if (!config.supabaseUrl || !config.supabasePublishableKey) {
    showNotice("Не налаштовано підключення до Supabase.",true);
    return;
  }
  supabase = createClient(config.supabaseUrl,config.supabasePublishableKey,{
    auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true}
  });
  const {data:{user},error:userError} = await supabase.auth.getUser();
  if (userError || !user) {
    window.location.replace("./account.html");
    return;
  }
  const {data:profile,error} = await supabase.from("profiles")
    .select("role,approval_status").eq("id",user.id).maybeSingle();
  if (error || !profile || profile.role!=="mentor" || profile.approval_status!=="approved") {
    showNotice("Доступ до кабінету ментора заборонено. Потрібен підтверджений обліковий запис ментора.",true);
    return;
  }
  currentUser = user;
  await loadStudents();
}
filters.forEach(button=>button.addEventListener("click",()=>{
  activeFilter=button.dataset.filter;
  filters.forEach(item=>item.setAttribute("aria-pressed",String(item===button)));
  render();
}));
search.addEventListener("input",render);
refreshButton.addEventListener("click",loadStudents);
init();
