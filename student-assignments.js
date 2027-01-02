import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const config = window.PORTAL_CONFIG || {};
const root = document.getElementById("student-assignments");
if (root && config.supabaseUrl && config.supabasePublishableKey) {
  const supabase = createClient(config.supabaseUrl, config.supabasePublishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });
  const list = document.getElementById("student-assignments-list");
  let requestVersion = 0;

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
  const showMessage = (message, error = false) => {
    list.replaceChildren(el("div", error ? "assignment-empty error" : "assignment-empty", message));
  };

  function renderAttempt(submission) {
    const review = reviewOf(submission.assignment_reviews);
    const card = el("article", "assignment-attempt");
    const top = el("div", "assignment-attempt-top");
    let label = "Очікує перевірки";
    let stateClass = "waiting";
    if (review?.decision === "graded") {
      label = "Перевірено · " + review.score + " / 100";
      stateClass = "graded";
    } else if (review?.decision === "revision_requested") {
      label = "Потрібне доопрацювання";
      stateClass = "revision";
    }
    top.append(el("strong", "", "Надіслано: " + dateLabel(submission.submitted_at)));
    top.append(el("span", "assignment-state " + stateClass, label));
    card.append(top);
    if (submission.response_text) card.append(el("p", "assignment-response", submission.response_text));
    if (submission.submission_url) {
      const link = el("a", "assignment-external-link", "Відкрити роботу ↗");
      link.href = submission.submission_url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      card.append(link);
    }
    if (review?.feedback) {
      const feedback = el("div", "assignment-feedback");
      feedback.append(el("strong", "", "Коментар ментора"));
      feedback.append(el("p", "", review.feedback));
      card.append(feedback);
    }
    return { card, review };
  }

  function renderAssignment(assignment, submissions) {
    const card = el("article", "assignment-card");
    const header = el("div", "assignment-card-header");
    const titleGroup = el("div", "assignment-title-group");
    titleGroup.append(el("span", "assignment-module", "Модуль " + assignment.module_number));
    titleGroup.append(el("h3", "", assignment.title));
    header.append(titleGroup);
    const due = assignment.due_at ? new Date(assignment.due_at) : null;
    const isLate = due && !Number.isNaN(due.getTime()) && due.getTime() < Date.now();
    header.append(el("span", "assignment-deadline" + (isLate ? " late" : ""),
      assignment.due_at ? (isLate ? "Дедлайн минув · " : "Дедлайн · ") + dateLabel(assignment.due_at) : "Без дедлайну"));
    card.append(header);
    card.append(el("p", "assignment-description", assignment.description));

    const attempts = el("div", "assignment-attempts");
    const attemptViews = submissions.map(renderAttempt);
    if (attemptViews.length) {
      const latest = attemptViews[0];
      const older = attemptViews.slice(1);
      attempts.append(latest.card);
      if (older.length) {
        const details = el("details", "assignment-history");
        details.append(el("summary", "", "Попередні спроби (" + older.length + ")"));
        older.forEach(item => details.append(item.card));
        attempts.append(details);
      }
      card.append(attempts);
      const latestReview = latest.review;
      if (!latestReview) {
        card.append(el("p", "assignment-note", "Роботу отримано. Очікуй на перевірку ментора."));
      } else if (latestReview.decision === "graded") {
        card.append(el("p", "assignment-note success", "Завдання перевірено. Результат збережено."));
      }
    } else {
      card.append(el("p", "assignment-note", "Ти ще не надсилав це завдання."));
    }

    const latestReview = attemptViews[0]?.review;
    const canSubmit = !attemptViews.length || latestReview?.decision === "revision_requested";
    if (canSubmit) {
      const form = el("form", "assignment-submit-form");
      form.append(el("label", "assignment-field-label", attemptViews.length ? "Нова версія роботи" : "Твоя відповідь"));
      const response = el("textarea", "assignment-response-input");
      response.name = "response_text";
      response.rows = 4;
      response.maxLength = 12000;
      response.placeholder = "Опиши виконану роботу, додай SQL/Python-код або поясни своє рішення…";
      const linkLabel = el("label", "assignment-field-label", "Посилання на роботу (необов’язково)");
      const url = el("input", "assignment-url-input");
      url.type = "url";
      url.name = "submission_url";
      url.placeholder = "https://…";
      url.maxLength = 2048;
      const submit = el("button", "assignment-submit-button", "Надіслати на перевірку →");
      submit.type = "submit";
      form.append(response, linkLabel, url, submit);
      form.addEventListener("submit", async event => {
        event.preventDefault();
        const responseText = response.value.trim();
        const submissionUrl = url.value.trim();
        if (!responseText && !submissionUrl) {
          showMessage("Додай текст відповіді або посилання на виконану роботу.", true);
          return;
        }
        submit.disabled = true;
        submit.textContent = "Надсилаємо…";
        const { data: { user } } = await supabase.auth.getUser();
        const { error } = await supabase.from("assignment_submissions").insert({
          assignment_id: assignment.id,
          student_id: user.id,
          response_text: responseText,
          submission_url: submissionUrl || null
        });
        if (error) {
          submit.disabled = false;
          submit.textContent = "Надіслати на перевірку →";
          showMessage("Не вдалося надіслати роботу: " + error.message, true);
          return;
        }
        await loadAssignments(user);
      });
      card.append(form);
    }
    return card;
  }

  async function loadAssignments(user) {
    const version = ++requestVersion;
    if (!user) {
      root.classList.add("hidden");
      return;
    }
    const { data: profile, error: profileError } = await supabase.from("profiles")
      .select("role,approval_status").eq("id", user.id).maybeSingle();
    if (version !== requestVersion) return;
    if (profileError || !profile || profile.role !== "student" || profile.approval_status !== "approved") {
      root.classList.add("hidden");
      return;
    }
    root.classList.remove("hidden");
    list.replaceChildren(el("div", "assignment-empty", "Завантажуємо завдання…"));
    const [assignmentsResult, submissionsResult] = await Promise.all([
      supabase.from("assignments").select("id,title,description,module_number,due_at,created_at")
        .eq("status", "published").order("created_at", { ascending: false }),
      supabase.from("assignment_submissions")
        .select("id,assignment_id,response_text,submission_url,submitted_at,assignment_reviews(id,decision,score,feedback,reviewed_at)")
        .eq("student_id", user.id).order("submitted_at", { ascending: false })
    ]);
    if (version !== requestVersion) return;
    if (assignmentsResult.error || submissionsResult.error) {
      showMessage("Не вдалося завантажити завдання. Онови сторінку або звернися до ментора.", true);
      return;
    }
    const assignments = assignmentsResult.data || [];
    const submissionsByAssignment = new Map();
    for (const submission of submissionsResult.data || []) {
      if (!submissionsByAssignment.has(submission.assignment_id)) submissionsByAssignment.set(submission.assignment_id, []);
      submissionsByAssignment.get(submission.assignment_id).push(submission);
    }
    list.replaceChildren();
    if (!assignments.length) {
      list.append(el("div", "assignment-empty", "Поки немає опублікованих завдань. Коли ментор додасть роботу, вона з’явиться тут."));
      return;
    }
    assignments.forEach(assignment => list.append(
      renderAssignment(assignment, submissionsByAssignment.get(assignment.id) || [])
    ));
  }

  supabase.auth.onAuthStateChange((_event, session) => {
    setTimeout(() => loadAssignments(session?.user || null), 0);
  });
  supabase.auth.getSession().then(({ data: { session } }) => loadAssignments(session?.user || null));
}
