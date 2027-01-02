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
let progressByStudent = new Map();
let progressLoadError = false;
const COURSE_MODULES = [
  {number:1,title:"Вступ до Data Engineering",folder:"Module_1_Data_Engineering_Basics",lessons:[
    ["Теорія 1.1", "theory.html", false],
    ["Практичний кейс","practical_case_task.html"],["Самоперевірка","module1_self_check_explained.html"],["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:2,title:"Git та інструменти розробки",folder:"Module_2_Git_and_Development_Tools",lessons:[
    ["Теорія 2.1", "lessons/2-1.html", false],
    ["Теорія 2.2", "lessons/2-2.html", false],
    ["Теорія 2.3", "lessons/2-3.html", false],
    ["Теорія 2.4", "lessons/2-4.html", false],
    ["Теорія 2.5", "lessons/2-5.html", false],
    ["Теорія 2.6", "lessons/2-6.html", false],
    ["2.1 · Основи контролю версій","Lesson_2_1_Git_History/index.html"],["2.2 · Основні команди Git","Lesson_2_2_Git_Commands/index.html"],
    ["2.3 · Робота з гілками","Lesson_2_3_Git_Branches/index.html"],["Merge Conflicts","Lesson_2_3_Merge_Conflicts/index.html"],
    ["Pull Requests","Lesson_2_3_Pull_Requests/index.html"],["2.4 · Організація Python-проєктів","Lesson_2_4_Repository_Organization/index.html"],
    ["2.5 · Робота з терміналом","Lesson_2_5_Terminal/index.html"],["2.6 · Віртуальні середовища Python","Lesson_2_6_Python_Virtual_Environments/index.html"],
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:3,title:"Основи Python",folder:"Module_3_Python",lessons:[
    ["Теорія 3.1", "lessons/3-1.html", false],
    ["Теорія 3.2", "lessons/3-2.html", false],
    ["Теорія 3.3", "lessons/3-3.html", false],
    ["Теорія 3.4", "lessons/3-4.html", false],
    ["Теорія 3.5", "lessons/3-5.html", false],
    ["Теорія 3.6", "lessons/3-6.html", false],
    ["Теорія 3.7", "lessons/3-7.html", false],
    ["Теорія 3.8", "lessons/3-8.html", false],
    ["Теорія 3.9", "lessons/3-9.html", false],
    ["Теорія 3.10", "lessons/3-10.html", false],
    ["Теорія 3.11", "lessons/3-11.html", false],
    ["Теорія 3.12", "lessons/3-12.html", false],
    ["Теорія 3.13", "lessons/3-13.html", false],
    ...["intro_python","variables_types","operators_expressions","conditionals","loops","lists_tuples","dicts_sets","functions","strings_dates","files","exceptions","modules_environment","pandas"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:4,title:"Основи SQL",folder:"Module_4_SQL",lessons:[
    ["Теорія 4.1", "lessons/4-1.html", false],
    ["Теорія 4.2", "lessons/4-2.html", false],
    ["Теорія 4.3", "lessons/4-3.html", false],
    ["Теорія 4.4", "lessons/4-4.html", false],
    ["Теорія 4.5", "lessons/4-5.html", false],
    ["Теорія 4.6", "lessons/4-6.html", false],
    ["Теорія 4.7", "lessons/4-7.html", false],
    ["Теорія 4.8", "lessons/4-8.html", false],
    ...["03_selection_1","04_selection_2","05_data_manipulation","06_advanced_sql","07_databases_tables"].map((slug,i)=>["Урок "+(i+3),slug+"_task.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:5,title:"Python для роботи з даними",folder:"Module_5_Python_Data_Work",lessons:[
    ["Теорія 5.1", "lessons/5-1.html", false],
    ["Теорія 5.2", "lessons/5-2.html", false],
    ["Теорія 5.3", "lessons/5-3.html", false],
    ["Теорія 5.4", "lessons/5-4.html", false],
    ["Теорія 5.5", "lessons/5-5.html", false],
    ["Теорія 5.6", "lessons/5-6.html", false],
    ["Теорія 5.7", "lessons/5-7.html", false],
    ...["files","datetime","regex","api","pandas","data_cleaning","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:6,title:"PostgreSQL та моделювання даних",folder:"Module_6_PostgreSQL_Modeling",lessons:[
    ["Теорія 6.1", "lessons/6-1.html", false],
    ["Теорія 6.2", "lessons/6-2.html", false],
    ["Теорія 6.3", "lessons/6-3.html", false],
    ["Теорія 6.4", "lessons/6-4.html", false],
    ["Теорія 6.5", "lessons/6-5.html", false],
    ["Теорія 6.6", "lessons/6-6.html", false],
    ...["postgresql","relationships","normalization","indexes_transactions","query_optimization","analytical_model"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:7,title:"Data Pipelines та ETL-процеси",folder:"Module_7_ETL_Pipelines",lessons:[
    ["Теорія 7.1", "lessons/7-1.html", false],
    ["Теорія 7.2", "lessons/7-2.html", false],
    ["Теорія 7.3", "lessons/7-3.html", false],
    ["Теорія 7.4", "lessons/7-4.html", false],
    ["Теорія 7.5", "lessons/7-5.html", false],
    ["Теорія 7.6", "lessons/7-6.html", false],
    ["Теорія 7.7", "lessons/7-7.html", false],
    ...["pipeline_basics","etl_elt","extract","transform","load","reliability","first_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:8,title:"Docker та контейнеризація",folder:"Module_8_Docker",lessons:[
    ["Теорія 8.1", "lessons/8-1.html", false],
    ["Теорія 8.2", "lessons/8-2.html", false],
    ["Теорія 8.3", "lessons/8-3.html", false],
    ["Теорія 8.4", "lessons/8-4.html", false],
    ["Теорія 8.5", "lessons/8-5.html", false],
    ["Теорія 8.6", "lessons/8-6.html", false],
    ["Теорія 8.7", "lessons/8-7.html", false],
    ...["containerization","docker_basics","docker_commands","dockerfile","volumes_networks","compose","docker_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:9,title:"Big Data та Apache Spark",folder:"Module_9_Spark",lessons:[
    ["Теорія 9.1", "lessons/9-1.html", false],
    ["Теорія 9.2", "lessons/9-2.html", false],
    ["Теорія 9.3", "lessons/9-3.html", false],
    ["Теорія 9.4", "lessons/9-4.html", false],
    ["Теорія 9.5", "lessons/9-5.html", false],
    ["Теорія 9.6", "lessons/9-6.html", false],
    ["Теорія 9.7", "lessons/9-7.html", false],
    ["Теорія 9.8", "lessons/9-8.html", false],
    ...Array.from({length:8},(_,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_spark_homework.html"]),["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:10,title:"Data Quality та тестування",folder:"Module_10_Data_Quality",lessons:[
    ["Теорія 10.1", "lessons/10-1.html", false],
    ["Теорія 10.2", "lessons/10-2.html", false],
    ["Теорія 10.3", "lessons/10-3.html", false],
    ["Теорія 10.4", "lessons/10-4.html", false],
    ["Теорія 10.5", "lessons/10-5.html", false],
    ...["quality","validation","pytest","etl_tests","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:11,title:"Apache Airflow та оркестрація",folder:"Module_11_Airflow",lessons:[
    ["Теорія 11.1", "lessons/11-1.html", false],
    ["Теорія 11.2", "lessons/11-2.html", false],
    ["Теорія 11.3", "lessons/11-3.html", false],
    ["Теорія 11.4", "lessons/11-4.html", false],
    ["Теорія 11.5", "lessons/11-5.html", false],
    ["Теорія 11.6", "lessons/11-6.html", false],
    ["Теорія 11.7", "lessons/11-7.html", false],
    ["Теорія 11.8", "lessons/11-8.html", false],
    ...["orchestration","architecture","dag","schedule","features","errors","integration","airflow_docker"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:12,title:"Підсумковий Data Engineering проєкт",folder:"Module_12_Final_Project",lessons:[
    ["Теорія 12.1", "lessons/theory-12-1.html", false],
    ["Теорія 12.2", "lessons/theory-12-2.html", false],
    ["Теорія 12.3", "lessons/theory-12-3.html", false],
    ["Теорія 12.4", "lessons/theory-12-4.html", false],
    ["Теорія 12.5", "lessons/theory-12-5.html", false],
    ["Теорія 12.6", "lessons/theory-12-6.html", false],
    ["Теорія 12.7", "lessons/theory-12-7.html", false],
    ...["planning","extract","transform","quality","airflow","docker","documentation"].map((slug,i)=>["Етап "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"])]}
 ].map(module=>({...module,paths:module.lessons.map(([,file])=>module.folder+"/"+file),requiredPaths:module.lessons.filter(([, ,required])=>required!==false).map(([,file])=>module.folder+"/"+file)}));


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
function buildStudentProgress(student) {
  const section = document.createElement("section");
  section.className = "student-progress";
  section.setAttribute("aria-label","Навчальний прогрес студента");
  if (progressLoadError) {
    section.textContent = "Не вдалося завантажити прогрес цього студента.";
    section.classList.add("progress-load-error");
    return section;
  }
  const records = progressByStudent.get(student.id) || [];
  const byLesson = new Map(records.map(row => [row.lesson_id,row]));
  const total = COURSE_MODULES.reduce((sum,module)=>sum+module.paths.length,0);
  const completed = COURSE_MODULES.reduce((sum,module)=>sum+module.paths.filter(path=>byLesson.get(path)?.status==="completed").length,0);
  const percent = total ? Math.round(completed/total*100) : 0;
  const latest = records.map(row=>row.last_activity_at).filter(Boolean).sort((a,b)=>new Date(b)-new Date(a))[0];

  const header = document.createElement("div");
  header.className = "student-progress-header";
  const heading = document.createElement("strong");
  heading.textContent = "Прогрес курсу";
  const count = document.createElement("span");
  count.textContent = completed+" / "+total+" матеріалів · "+percent+"%";
  header.append(heading,count);

  const track = document.createElement("div");
  track.className = "mentor-progress-track";
  const fill = document.createElement("span");
  fill.style.width = percent+"%";
  track.append(fill);

  const activity = document.createElement("div");
  activity.className = "student-progress-activity";
  activity.textContent = "Остання активність: "+(latest ? dateLabel(latest) : "ще не розпочато");

  const details = document.createElement("details");
  details.className = "module-progress-details";
  const summary = document.createElement("summary");
  summary.textContent = "Детально за модулями";
  details.append(summary);
  const moduleList = document.createElement("div");
  moduleList.className = "mentor-module-list";

  for (const module of COURSE_MODULES) {
    const done = module.paths.filter(path=>byLesson.get(path)?.status==="completed").length;
    const started = module.paths.filter(path=>byLesson.has(path)).length;
    const modulePercent = Math.round(done/module.paths.length*100);
    const row = document.createElement("div");
    row.className = "mentor-module-row";
    const top = document.createElement("div");
    top.className = "mentor-module-top";
    const title = document.createElement("span");
    title.textContent = "Модуль "+module.number+". "+module.title;
    const stat = document.createElement("strong");
    stat.textContent = done+"/"+module.paths.length+" · "+modulePercent+"%";
    top.append(title,stat);
    const bar = document.createElement("div");
    bar.className = "mentor-module-track";
    const barFill = document.createElement("span");
    barFill.style.width = modulePercent+"%";
    bar.append(barFill);
    row.append(top,bar);
    if (done) {
      const list = document.createElement("ul");
      list.className = "mentor-completed-list";
      module.lessons.forEach(([label],i)=>{
        if (byLesson.get(module.paths[i])?.status==="completed") {
          const item = document.createElement("li");
          item.textContent = label;
          list.append(item);
        }
      });
      row.append(list);
    } else if (started) {
      const note = document.createElement("div");
      note.className = "mentor-module-started";
      note.textContent = "Розпочато матеріалів: "+started;
      row.append(note);
    }
    moduleList.append(row);
  }
  details.append(moduleList);
  section.append(header,track,activity,details);
  return section;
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
    if (student.approval_status === "approved") {
      card.append(buildStudentProgress(student));
      const reportLink = document.createElement("a");
      reportLink.className = "student-report-link";
      reportLink.href = "./student-progress.html?student_id=" + encodeURIComponent(student.id);
      reportLink.textContent = "Відкрити детальний звіт →";
      card.append(reportLink);
    }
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
  progressByStudent = new Map();
  progressLoadError = false;
  const approvedIds = students.filter(student=>student.approval_status==="approved").map(student=>student.id);
  if (approvedIds.length) {
    const {data:progressRows,error:progressError} = await supabase.from("lesson_progress")
      .select("user_id,lesson_id,status,last_activity_at,completed_at")
      .in("user_id",approvedIds);
    if (progressError) {
      progressLoadError = true;
    } else {
      for (const row of progressRows || []) {
        if (!progressByStudent.has(row.user_id)) progressByStudent.set(row.user_id,[]);
        progressByStudent.get(row.user_id).push(row);
      }
    }
  }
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
