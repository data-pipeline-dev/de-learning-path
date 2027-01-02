import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const config = window.PORTAL_CONFIG || {};
const notice = document.getElementById("assignment-notice");
const workspace = document.getElementById("assignment-workspace");
const form = document.getElementById("assignment-create-form");
const list = document.getElementById("mentor-assignment-list");
const refreshButton = document.getElementById("assignment-refresh");
let supabase;
let currentUser;

const MODULES = [
  "Вступ до Data Engineering", "Git та інструменти розробки", "Основи Python", "Основи SQL",
  "Python для роботи з даними", "PostgreSQL та моделювання даних", "Data Pipelines та ETL-процеси",
  "Docker та контейнеризація", "Big Data та Apache Spark", "Data Quality та тестування",
  "Apache Airflow та оркестрація", "Підсумковий Data Engineering проєкт"
];
const el = (tag, className, text) => {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = String(text);
  return node;
};
const reviewOf = value => Array.isArray(value) ? (value[0] || null) : (value || null);
const dateLabel = value => {
  if (!value) return "Без дедлайну";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "Без дедлайну" :
    new Intl.DateTimeFormat("uk-UA", { dateStyle: "medium", timeStyle: "short" }).format(date);
};
function showNotice(message, error = false) {
  notice.textContent = message;
  notice.classList.toggle("error", error);
  notice.classList.remove("hidden");
}
function statusLabel(status) {
  return ({ draft: "Чернетка", published: "Опубліковано", archived: "В архіві" })[status] || status;
}
function renderSubmission(submission, profile) {
  const card = el("article", "mentor-submission");
  const header = el("div", "mentor-submission-header");
  const identity = el("div", "mentor-submission-identity");
  identity.append(el("strong", "", profile?.display_name || "Студент"));
  if (profile?.email) identity.append(el("span", "", profile.email));
  header.append(identity, el("span", "mentor-submission-date", dateLabel(submission.submitted_at)));
  card.append(header);
  if (submission.response_text) card.append(el("p", "mentor-submission-response", submission.response_text));
  if (submission.submission_url) {
    const link = el("a", "mentor-submission-link", "Відкрити роботу ↗");
    link.href = submission.submission_url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    card.append(link);
  }

  const currentReview = reviewOf(submission.assignment_reviews);
  const reviewForm = el("form", "mentor-review-form");
  const heading = el("strong", "", currentReview ? "Оновити перевірку" : "Перевірити роботу");
  const decisionLabel = el("label", "mentor-field", "Рішення");
  const decision = el("select");
  decision.name = "decision";
  [["graded","Оцінено"],["revision_requested","Потрібне доопрацювання"]].forEach(([value,label]) => {
    const option = el("option", "", label);
    option.value = value;
    decision.append(option);
  });
  decision.value = currentReview?.decision || "graded";
  decisionLabel.append(decision);
  const scoreLabel = el("label", "mentor-field", "Оцінка (0–100)");
  const score = el("input");
  score.type = "number";
  score.name = "score";
  score.min = "0";
  score.max = "100";
  score.step = "0.5";
  score.value = currentReview?.score ?? "";
  scoreLabel.append(score);
  const feedbackLabel = el("label", "mentor-field", "Коментар студенту");
  const feedback = el("textarea");
  feedback.name = "feedback";
  feedback.rows = 3;
  feedback.maxLength = 5000;
  feedback.value = currentReview?.feedback || "";
  feedback.placeholder = "Що виконано добре? Що потрібно виправити або покращити?";
  feedbackLabel.append(feedback);
  const save = el("button", "mentor-review-button", "Зберегти результат");
  save.type = "submit";
  reviewForm.append(heading, decisionLabel, scoreLabel, feedbackLabel, save);
  decision.addEventListener("change", () => {
    score.disabled = decision.value === "revision_requested";
    if (score.disabled) score.value = "";
  });
  decision.dispatchEvent(new Event("change"));
  reviewForm.addEventListener("submit", async event => {
    event.preventDefault();
    const choice = decision.value;
    const numericScore = score.value === "" ? null : Number(score.value);
    if (choice === "graded" && (numericScore === null || numericScore < 0 || numericScore > 100)) {
      showNotice("Для оцінювання вкажи бал від 0 до 100.", true);
      return;
    }
    save.disabled = true;
    save.textContent = "Зберігаємо…";
    const payload = {
      submission_id: submission.id,
      reviewer_id: currentUser.id,
      decision: choice,
      score: choice === "graded" ? numericScore : null,
      feedback: feedback.value.trim(),
      reviewed_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };
    const result = currentReview
      ? await supabase.from("assignment_reviews").update(payload).eq("id", currentReview.id)
      : await supabase.from("assignment_reviews").insert(payload);
    if (result.error) {
      showNotice("Не вдалося зберегти перевірку: " + result.error.message, true);
      save.disabled = false;
      save.textContent = "Зберегти результат";
      return;
    }
    showNotice("Результат перевірки збережено.");
    await loadAssignments();
  });
  card.append(reviewForm);
  if (currentReview) {
    card.append(el("p", "mentor-current-review", currentReview.decision === "graded"
      ? "Поточний результат: " + currentReview.score + " / 100"
      : "Очікує доопрацювання студентом."));
  }
  return card;
}
function renderAssignment(assignment, submissions, profilesById) {
  const card = el("article", "mentor-assignment-card");
  const header = el("div", "mentor-assignment-header");
  const title = el("div", "mentor-assignment-title");
  title.append(el("span", "assignment-module", "Модуль " + assignment.module_number));
  title.append(el("h2", "", assignment.title));
  title.append(el("p", "", "Дедлайн: " + dateLabel(assignment.due_at)));
  header.append(title);
  header.append(el("span", "assignment-status " + assignment.status, statusLabel(assignment.status)));
  card.append(header, el("p", "mentor-assignment-description", assignment.description));

  const actions = el("div", "mentor-assignment-actions");
  if (assignment.status !== "published") {
    const publish = el("button", "secondary", "Опублікувати");
    publish.type = "button";
    publish.addEventListener("click", () => changeStatus(assignment.id, "published"));
    actions.append(publish);
  } else {
    const unpublish = el("button", "secondary", "Зняти з публікації");
    unpublish.type = "button";
    unpublish.addEventListener("click", () => changeStatus(assignment.id, "draft"));
    actions.append(unpublish);
  }
  if (assignment.status !== "archived") {
    const archive = el("button", "secondary danger", "В архів");
    archive.type = "button";
    archive.addEventListener("click", () => changeStatus(assignment.id, "archived"));
    actions.append(archive);
  }
  card.append(actions);

  const details = el("details", "mentor-submissions");
  const reviewedCount = submissions.filter(item => reviewOf(item.assignment_reviews)).length;
  details.append(el("summary", "", "Роботи студентів · " + submissions.length +
    " отримано · " + (submissions.length - reviewedCount) + " очікують перевірки"));
  if (!submissions.length) {
    details.append(el("p", "assignment-empty", "Поки ніхто не надіслав роботу."));
  } else {
    submissions.forEach(submission => details.append(
      renderSubmission(submission, profilesById.get(submission.student_id))
    ));
  }
  card.append(details);
  return card;
}
async function changeStatus(id, status) {
  const { error } = await supabase.from("assignments")
    .update({ status, updated_at: new Date().toISOString() }).eq("id", id);
  if (error) {
    showNotice("Не вдалося змінити статус: " + error.message, true);
    return;
  }
  showNotice("Статус завдання оновлено.");
  await loadAssignments();
}
async function loadAssignments() {
  refreshButton.disabled = true;
  showNotice("Завантажуємо завдання та роботи студентів…");
  const { data: assignments, error: assignmentError } = await supabase.from("assignments")
    .select("id,title,description,module_number,due_at,status,created_at")
    .order("created_at", { ascending: false });
  if (assignmentError) {
    refreshButton.disabled = false;
    showNotice("Не вдалося завантажити завдання: " + assignmentError.message, true);
    return;
  }
  const { data: submissions, error: submissionsError } = await supabase.from("assignment_submissions")
    .select("id,assignment_id,student_id,response_text,submission_url,submitted_at,assignment_reviews(id,decision,score,feedback,reviewed_at)")
    .order("submitted_at", { ascending: false });
  if (submissionsError) {
    refreshButton.disabled = false;
    showNotice("Не вдалося завантажити роботи: " + submissionsError.message, true);
    return;
  }
  const studentIds = [...new Set((submissions || []).map(item => item.student_id))];
  let profilesById = new Map();
  if (studentIds.length) {
    const { data: profiles, error: profilesError } = await supabase.from("profiles")
      .select("id,display_name,email").in("id", studentIds);
    if (profilesError) {
      refreshButton.disabled = false;
      showNotice("Не вдалося завантажити профілі студентів: " + profilesError.message, true);
      return;
    }
    profilesById = new Map((profiles || []).map(profile => [profile.id, profile]));
  }
  const submissionsByAssignment = new Map();
  for (const submission of submissions || []) {
    if (!submissionsByAssignment.has(submission.assignment_id)) submissionsByAssignment.set(submission.assignment_id, []);
    submissionsByAssignment.get(submission.assignment_id).push(submission);
  }
  list.replaceChildren();
  if (!(assignments || []).length) {
    list.append(el("div", "assignment-empty", "Ще немає завдань. Створи першу чернетку у формі вище."));
  } else {
    assignments.forEach(assignment => list.append(renderAssignment(
      assignment, submissionsByAssignment.get(assignment.id) || [], profilesById
    )));
  }
  workspace.classList.remove("hidden");
  notice.classList.add("hidden");
  refreshButton.disabled = false;
}
async function init() {
  if (!config.supabaseUrl || !config.supabasePublishableKey) {
    showNotice("Не налаштовано підключення до Supabase.", true);
    return;
  }
  supabase = createClient(config.supabaseUrl, config.supabasePublishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });
  const { data: { user }, error: userError } = await supabase.auth.getUser();
  if (userError || !user) {
    window.location.replace("./account.html");
    return;
  }
  const { data: profile, error } = await supabase.from("profiles")
    .select("role,approval_status").eq("id", user.id).maybeSingle();
  if (error || !profile || profile.role !== "mentor" || profile.approval_status !== "approved") {
    showNotice("Доступ заборонено. Потрібен підтверджений обліковий запис ментора.", true);
    return;
  }
  currentUser = user;
  await loadAssignments();
}
MODULES.forEach((name, index) => {
  const option = el("option", "", "Модуль " + (index + 1) + " · " + name);
  option.value = String(index + 1);
  document.getElementById("assignment-module").append(option);
});
form.addEventListener("submit", async event => {
  event.preventDefault();
  const title = form.elements.title.value.trim();
  const description = form.elements.description.value.trim();
  const moduleNumber = Number(form.elements.module_number.value);
  const dueValue = form.elements.due_at.value;
  if (!title || !description || !moduleNumber) {
    showNotice("Заповни назву, опис і модуль завдання.", true);
    return;
  }
  const submit = form.querySelector("button[type=submit]");
  submit.disabled = true;
  submit.textContent = "Створюємо…";
  const { error } = await supabase.from("assignments").insert({
    title,
    description,
    module_number: moduleNumber,
    due_at: dueValue ? new Date(dueValue).toISOString() : null,
    status: "draft",
    created_by: currentUser.id
  });
  submit.disabled = false;
  submit.textContent = "Створити чернетку";
  if (error) {
    showNotice("Не вдалося створити завдання: " + error.message, true);
    return;
  }
  form.reset();
  showNotice("Чернетку створено. Перевір її та опублікуй, коли вона буде готова.");
  await loadAssignments();
});
refreshButton.addEventListener("click", loadAssignments);
init();
