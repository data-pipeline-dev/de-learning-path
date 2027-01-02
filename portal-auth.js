import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const config = window.PORTAL_CONFIG || {};
const setupWarning = document.getElementById("setup-warning");
const authView = document.getElementById("auth-view");
const dashboardView = document.getElementById("dashboard-view");
const messageBox = document.getElementById("portal-message");
const loginForm = document.getElementById("login-form");
const signupForm = document.getElementById("signup-form");
const pageTitle = document.getElementById("page-title");
const pageIntro = document.getElementById("page-intro");
const tabs = [...document.querySelectorAll("[data-mode]")];

function showMessage(message, isError = false) {
  messageBox.textContent = message;
  messageBox.classList.toggle("error", isError);
  messageBox.classList.add("show");
}
function clearMessage() {
  messageBox.textContent = "";
  messageBox.classList.remove("show", "error");
}
function setBusy(form, busy) {
  const button = form.querySelector("button[type=submit]");
  button.disabled = busy;
  button.textContent = busy ? "Зачекай…" : (form === loginForm ? "Увійти" : "Створити акаунт");
}
function setMode(mode) {
  clearMessage();
  loginForm.classList.toggle("hidden", mode !== "login");
  signupForm.classList.toggle("hidden", mode !== "signup");
  tabs.forEach(tab => tab.setAttribute("aria-selected", String(tab.dataset.mode === mode)));
}
tabs.forEach(tab => tab.addEventListener("click", () => setMode(tab.dataset.mode)));

if (!config.supabaseUrl || !config.supabasePublishableKey ||
    config.supabasePublishableKey === "PASTE_SUPABASE_PUBLISHABLE_KEY_HERE") {
  setupWarning.textContent = "Потрібно налаштувати Supabase Publishable key у файлі portal-config.js. Використовуй лише Publishable key — ніколи не вставляй service_role або інші секретні ключі.";
  setupWarning.classList.remove("hidden");
  [...loginForm.elements, ...signupForm.elements].forEach(el => el.disabled = true);
} else {
  const supabase = createClient(config.supabaseUrl, config.supabasePublishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });

const COURSE_MODULES = [
  { number:1, title:"Вступ до Data Engineering", folder:"Module_1_Data_Engineering_Basics", lessons:[
    ["Теорія 1.1", "theory.html", false],
    ["Практичний кейс", "practical_case_task.html"],
    ["Самоперевірка", "module1_self_check_explained.html"],
    ["Практична лабораторія", "Practice_Lab/index.html"]
  ]},
  { number:2, title:"Git та інструменти розробки", folder:"Module_2_Git_and_Development_Tools", lessons:[
    ["Теорія 2.1", "lessons/2-1.html", false],
    ["Теорія 2.2", "lessons/2-2.html", false],
    ["Теорія 2.3", "lessons/2-3.html", false],
    ["Теорія 2.4", "lessons/2-4.html", false],
    ["Теорія 2.5", "lessons/2-5.html", false],
    ["Теорія 2.6", "lessons/2-6.html", false],
    ["2.1 · Основи контролю версій", "Lesson_2_1_Git_History/index.html"],
    ["2.2 · Основні команди Git", "Lesson_2_2_Git_Commands/index.html"],
    ["2.3 · Робота з гілками", "Lesson_2_3_Git_Branches/index.html"],
    ["Merge Conflicts", "Lesson_2_3_Merge_Conflicts/index.html"],
    ["Pull Requests", "Lesson_2_3_Pull_Requests/index.html"],
    ["2.4 · Організація Python-проєктів", "Lesson_2_4_Repository_Organization/index.html"],
    ["2.5 · Робота з терміналом", "Lesson_2_5_Terminal/index.html"],
    ["2.6 · Віртуальні середовища Python", "Lesson_2_6_Python_Virtual_Environments/index.html"],
    ["Практична лабораторія", "Practice_Lab/index.html"],
    ["Підсумковий проєкт", "Final_Project/index.html"]
  ]},
  { number:3, title:"Основи Python", folder:"Module_3_Python", lessons:[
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
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:4, title:"Основи SQL", folder:"Module_4_SQL", lessons:[
    ["Теорія 4.1", "lessons/4-1.html", false],
    ["Теорія 4.2", "lessons/4-2.html", false],
    ["Теорія 4.3", "lessons/4-3.html", false],
    ["Теорія 4.4", "lessons/4-4.html", false],
    ["Теорія 4.5", "lessons/4-5.html", false],
    ["Теорія 4.6", "lessons/4-6.html", false],
    ["Теорія 4.7", "lessons/4-7.html", false],
    ["Теорія 4.8", "lessons/4-8.html", false],
    ...["03_selection_1","04_selection_2","05_data_manipulation","06_advanced_sql","07_databases_tables"].map((slug,i)=>["Урок "+(i+3),slug+"_task.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],
    ["Підсумковий проєкт","Final_Project/index.html"]
  ]},
  { number:5, title:"Python для роботи з даними", folder:"Module_5_Python_Data_Work", lessons:[
    ["Теорія 5.1", "lessons/5-1.html", false],
    ["Теорія 5.2", "lessons/5-2.html", false],
    ["Теорія 5.3", "lessons/5-3.html", false],
    ["Теорія 5.4", "lessons/5-4.html", false],
    ["Теорія 5.5", "lessons/5-5.html", false],
    ["Теорія 5.6", "lessons/5-6.html", false],
    ["Теорія 5.7", "lessons/5-7.html", false],
    ...["files","datetime","regex","api","pandas","data_cleaning","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],
    ["Підсумковий проєкт","Final_Project/index.html"]
  ]},
  { number:6, title:"PostgreSQL та моделювання даних", folder:"Module_6_PostgreSQL_Modeling", lessons:[
    ["Теорія 6.1", "lessons/6-1.html", false],
    ["Теорія 6.2", "lessons/6-2.html", false],
    ["Теорія 6.3", "lessons/6-3.html", false],
    ["Теорія 6.4", "lessons/6-4.html", false],
    ["Теорія 6.5", "lessons/6-5.html", false],
    ["Теорія 6.6", "lessons/6-6.html", false],
    ...["postgresql","relationships","normalization","indexes_transactions","query_optimization","analytical_model"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:7, title:"Data Pipelines та ETL-процеси", folder:"Module_7_ETL_Pipelines", lessons:[
    ["Теорія 7.1", "lessons/7-1.html", false],
    ["Теорія 7.2", "lessons/7-2.html", false],
    ["Теорія 7.3", "lessons/7-3.html", false],
    ["Теорія 7.4", "lessons/7-4.html", false],
    ["Теорія 7.5", "lessons/7-5.html", false],
    ["Теорія 7.6", "lessons/7-6.html", false],
    ["Теорія 7.7", "lessons/7-7.html", false],
    ...["pipeline_basics","etl_elt","extract","transform","load","reliability","first_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:8, title:"Docker та контейнеризація", folder:"Module_8_Docker", lessons:[
    ["Теорія 8.1", "lessons/8-1.html", false],
    ["Теорія 8.2", "lessons/8-2.html", false],
    ["Теорія 8.3", "lessons/8-3.html", false],
    ["Теорія 8.4", "lessons/8-4.html", false],
    ["Теорія 8.5", "lessons/8-5.html", false],
    ["Теорія 8.6", "lessons/8-6.html", false],
    ["Теорія 8.7", "lessons/8-7.html", false],
    ...["containerization","docker_basics","docker_commands","dockerfile","volumes_networks","compose","docker_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:9, title:"Big Data та Apache Spark", folder:"Module_9_Spark", lessons:[
    ["Теорія 9.1", "lessons/9-1.html", false],
    ["Теорія 9.2", "lessons/9-2.html", false],
    ["Теорія 9.3", "lessons/9-3.html", false],
    ["Теорія 9.4", "lessons/9-4.html", false],
    ["Теорія 9.5", "lessons/9-5.html", false],
    ["Теорія 9.6", "lessons/9-6.html", false],
    ["Теорія 9.7", "lessons/9-7.html", false],
    ["Теорія 9.8", "lessons/9-8.html", false],
    ...Array.from({length:8},(_,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_spark_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:10, title:"Data Quality та тестування", folder:"Module_10_Data_Quality", lessons:[
    ["Теорія 10.1", "lessons/10-1.html", false],
    ["Теорія 10.2", "lessons/10-2.html", false],
    ["Теорія 10.3", "lessons/10-3.html", false],
    ["Теорія 10.4", "lessons/10-4.html", false],
    ["Теорія 10.5", "lessons/10-5.html", false],
    ...["quality","validation","pytest","etl_tests","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:11, title:"Apache Airflow та оркестрація", folder:"Module_11_Airflow", lessons:[
    ["Теорія 11.1", "lessons/11-1.html", false],
    ["Теорія 11.2", "lessons/11-2.html", false],
    ["Теорія 11.3", "lessons/11-3.html", false],
    ["Теорія 11.4", "lessons/11-4.html", false],
    ["Теорія 11.5", "lessons/11-5.html", false],
    ["Теорія 11.6", "lessons/11-6.html", false],
    ["Теорія 11.7", "lessons/11-7.html", false],
    ["Теорія 11.8", "lessons/11-8.html", false],
    ...["orchestration","architecture","dag","schedule","features","errors","integration","airflow_docker"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]
  ]},
  { number:12, title:"Підсумковий Data Engineering проєкт", folder:"Module_12_Final_Project", lessons:[
    ["Теорія 12.1", "lessons/theory-12-1.html", false],
    ["Теорія 12.2", "lessons/theory-12-2.html", false],
    ["Теорія 12.3", "lessons/theory-12-3.html", false],
    ["Теорія 12.4", "lessons/theory-12-4.html", false],
    ["Теорія 12.5", "lessons/theory-12-5.html", false],
    ["Теорія 12.6", "lessons/theory-12-6.html", false],
    ["Теорія 12.7", "lessons/theory-12-7.html", false],
    ...["planning","extract","transform","quality","airflow","docker","documentation"].map((slug,i)=>["Етап "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"])
  ]}
].map(module => ({
  ...module,
  indexPath: module.folder + "/index.html",
  paths: module.lessons.map(([,file]) => module.folder + "/" + file),
  requiredPaths: module.lessons.filter(([, , required]) => required !== false)
    .map(([,file]) => module.folder + "/" + file)
}));

  async function loadAccount() {
    clearMessage();
    document.getElementById("student-progress").classList.add("hidden");
    const { data: { user }, error: userError } = await supabase.auth.getUser();
    if (userError || !user) {
      authView.classList.remove("hidden");
      dashboardView.classList.add("hidden");
      pageTitle.textContent = "Твій навчальний кабінет";
      pageIntro.textContent = "Увійди або створи обліковий запис. Доступ до навчання відкривається після підтвердження email та схвалення ментором.";
      return;
    }

    const { data: profile, error } = await supabase
      .from("profiles")
      .select("display_name, role, approval_status, rejection_reason, github_user_id, github_username")
      .eq("id", user.id)
      .maybeSingle();

    authView.classList.add("hidden");
    dashboardView.classList.remove("hidden");
    const status = document.getElementById("account-status");
    const actions = document.getElementById("dashboard-actions");
    actions.replaceChildren();

    if (error || !profile) {
      status.innerHTML = "<strong>Не вдалося завантажити профіль</strong><p>Спробуй оновити сторінку. Якщо проблема повториться, звернися до ментора.</p>";
      return;
    }

    const name = profile.display_name || user.email || "Студент";
    pageTitle.textContent = "Вітаємо, " + name + "!";
    pageIntro.textContent = "Стан твого облікового запису Data Engineering Mentor.";

    async function loadStudentProgress(userId) {
      const section = document.getElementById("student-progress");
      const summary = document.getElementById("course-progress-summary");
      const list = document.getElementById("module-progress-list");
      section.classList.remove("hidden");
      summary.innerHTML = '<div class="progress-loading">Завантажуємо прогрес…</div>';
      list.replaceChildren();

      const { data, error } = await supabase.from("lesson_progress")
        .select("lesson_id,status,completed_at,last_activity_at")
        .eq("user_id", userId);

      if (error) {
        summary.innerHTML = "";
        const message = document.createElement("div");
        message.className = "progress-error";
        message.textContent = "Не вдалося завантажити прогрес. Онови сторінку або звернися до ментора.";
        list.append(message);
        return;
      }

      const records = new Map((data || []).map(row => [row.lesson_id, row]));
      const total = COURSE_MODULES.reduce((sum, module) => sum + module.paths.length, 0);
      const completed = COURSE_MODULES.reduce((sum, module) =>
        sum + module.paths.filter(path => records.get(path)?.status === "completed").length, 0);
      const percent = total ? Math.round(completed / total * 100) : 0;
      let unlockedThrough = 1;
      for (const module of COURSE_MODULES) {
        if (!module.requiredPaths.length || !module.requiredPaths.every(path => records.get(path)?.status === "completed")) break;
        unlockedThrough = Math.min(module.number + 1, COURSE_MODULES.length);
      }

      const ring = document.createElement("div");
      ring.className = "progress-ring";
      ring.style.setProperty("--progress", percent + "%");
      const ringValue = document.createElement("strong");
      ringValue.textContent = percent + "%";
      ring.append(ringValue);

      const copy = document.createElement("div");
      copy.className = "course-progress-copy";
      const title = document.createElement("strong");
      title.textContent = "Завершено " + completed + " із " + total + " навчальних матеріалів";
      const caption = document.createElement("span");
      caption.textContent = "Загальний прогрес за всіма 12 модулями";
      const track = document.createElement("div");
      track.className = "progress-track";
      const fill = document.createElement("span");
      fill.style.width = percent + "%";
      track.append(fill);
      copy.append(title, caption, track);
      summary.replaceChildren(ring, copy);

      for (const module of COURSE_MODULES) {
        const moduleCompleted = module.paths.filter(path => records.get(path)?.status === "completed");
        const moduleStarted = module.paths.filter(path => records.has(path));
        const modulePercent = Math.round(moduleCompleted.length / module.paths.length * 100);
        const card = document.createElement("article");
        card.className = "module-progress-card";

        const top = document.createElement("div");
        top.className = "module-progress-top";
        const moduleTitle = document.createElement("div");
        moduleTitle.className = "module-progress-title";
        moduleTitle.textContent = "Модуль " + module.number + ". " + module.title;
        const count = document.createElement("div");
        count.className = "module-progress-count";
        count.textContent = moduleCompleted.length + " / " + module.paths.length + " завершено";
        top.append(moduleTitle, count);

        const bottom = document.createElement("div");
        bottom.className = "module-progress-bottom";
        const bar = document.createElement("div");
        bar.className = "progress-track";
        const barFill = document.createElement("span");
        barFill.style.width = modulePercent + "%";
        bar.append(barFill);
        const percentLabel = document.createElement("span");
        percentLabel.className = "module-progress-percent";
        percentLabel.textContent = modulePercent + "%";
        bottom.append(bar, percentLabel);

        card.append(top, bottom);

        if (moduleCompleted.length) {
          const completedList = document.createElement("ul");
          completedList.className = "module-completed-list";
          module.lessons.filter(([,file],i) => records.get(module.paths[i])?.status === "completed")
            .slice(0, 4).forEach(([label]) => {
              const item = document.createElement("li");
              item.textContent = label;
              completedList.append(item);
            });
          if (moduleCompleted.length > 4) {
            const more = document.createElement("li");
            more.textContent = "Ще " + (moduleCompleted.length - 4);
            completedList.append(more);
          }
          card.append(completedList);
        } else if (moduleStarted.length) {
          const started = document.createElement("div");
          started.className = "module-progress-count";
          started.style.marginTop = "7px";
          started.textContent = "Розпочато: " + moduleStarted.length;
          card.append(started);
        }

        if (module.number <= unlockedThrough) {
          const open = document.createElement("a");
          open.className = "module-open";
          open.href = "./protected-module.html?path=" + encodeURIComponent(module.indexPath);
          open.textContent = "Відкрити модуль →";
          card.append(open);
        } else {
          const locked = document.createElement("span");
          locked.className = "module-open module-locked";
          locked.textContent = "🔒 Спочатку заверши модуль " + (module.number - 1);
          card.append(locked);
        }
        list.append(card);
      }
    }

    if (profile.approval_status === "pending") {
      status.innerHTML = "<strong>Очікуємо підтвердження ментора</strong><p>Твій акаунт створено. Після перевірки ментор відкриє доступ до навчальних матеріалів. Можеш повернутися на цю сторінку пізніше.</p>";
    } else if (profile.approval_status === "rejected") {
      status.innerHTML = "<strong>Заявку не схвалено</strong><p></p>";
      if (profile.rejection_reason) status.querySelector("p").textContent = profile.rejection_reason;
      else status.querySelector("p").textContent = "Звернися до ментора, щоб уточнити деталі.";
    } else if (profile.approval_status === "approved") {
      const roleLabel = profile.role === "mentor" ? "Обліковий запис ментора активний." : "Твій доступ до навчання активовано.";
      status.innerHTML = "<strong>Доступ підтверджено</strong><p></p>";
      status.querySelector("p").textContent = roleLabel;
      if (profile.role === "student") {
        await loadStudentProgress(user.id);
      }
      if (profile.role === "mentor") {
        const mentorLink = document.createElement("a");
        mentorLink.className = "linkbtn";
        mentorLink.href = "./mentor.html";
        mentorLink.textContent = "Відкрити кабінет ментора →";
        actions.append(mentorLink);
      }
      const courseLink = document.createElement("a");
      courseLink.className = "linkbtn";
      courseLink.href = "./index.html#catalog";
      courseLink.textContent = "Перейти до програми курсу →";
      actions.append(courseLink);
    } else {
      status.innerHTML = "<strong>Статус облікового запису невідомий</strong><p>Звернися до ментора.</p>";
    }

    if (profile.role === "student") {
      const githubStatus = document.createElement("div");
      githubStatus.className = "github-link-status";
      if (profile.github_user_id && profile.github_username) {
        githubStatus.textContent = "GitHub підключено: @" + profile.github_username;
        githubStatus.setAttribute("role", "status");
      } else {
        const githubButton = document.createElement("button");
        githubButton.className = "signout";
        githubButton.type = "button";
        githubButton.textContent = "Підключити GitHub";
        githubButton.addEventListener("click", async () => {
          clearMessage();
          githubButton.disabled = true;
          githubButton.textContent = "Переходимо до GitHub…";
          const redirectTo = window.location.origin + window.location.pathname + "?github_link=1";
          const { error: linkError } = await supabase.auth.linkIdentity({
            provider: "github",
            options: { redirectTo }
          });
          if (linkError) {
            githubButton.disabled = false;
            githubButton.textContent = "Підключити GitHub";
            showMessage("Не вдалося підключити GitHub: " + linkError.message, true);
          }
        });
        githubStatus.append(githubButton);
      }
      actions.append(githubStatus);
    }

    const signOut = document.createElement("button");
    signOut.className = "signout";
    signOut.type = "button";
    signOut.textContent = "Вийти з акаунта";
    signOut.addEventListener("click", async () => {
      const worker = navigator.serviceWorker?.controller;
      if (worker) {
        const channel = new MessageChannel();
        await new Promise(resolve => {
          const timeout = setTimeout(resolve, 1500);
          channel.port1.onmessage = () => { clearTimeout(timeout); resolve(); };
          worker.postMessage({ type: "CLEAR_PRIVATE_COURSE_TOKEN" }, [channel.port2]);
        });
      }
      const { error: signOutError } = await supabase.auth.signOut();
      if (signOutError) showMessage(signOutError.message, true);
      else await loadAccount();
    });
    actions.append(signOut);
  }

  loginForm.addEventListener("submit", async event => {
    event.preventDefault();
    clearMessage();
    const form = new FormData(loginForm);
    const email = String(form.get("email") || "").trim();
    const password = String(form.get("password") || "");
    setBusy(loginForm, true);
    const { error } = await supabase.auth.signInWithPassword({ email, password });
    setBusy(loginForm, false);
    if (error) showMessage(error.message, true);
    else await loadAccount();
  });

  signupForm.addEventListener("submit", async event => {
    event.preventDefault();
    clearMessage();
    const form = new FormData(signupForm);
    const displayName = String(form.get("display_name") || "").trim();
    const email = String(form.get("email") || "").trim();
    const password = String(form.get("password") || "");
    const confirm = String(form.get("password_confirm") || "");
    if (password !== confirm) {
      showMessage("Паролі не збігаються.", true);
      return;
    }
    if (password.length < 8) {
      showMessage("Пароль має містити щонайменше 8 символів.", true);
      return;
    }
    setBusy(signupForm, true);
    const { data, error } = await supabase.auth.signUp({
      email,
      password,
      options: {
        data: { display_name: displayName },
        emailRedirectTo: window.location.href.split("?")[0]
      }
    });
    setBusy(signupForm, false);
    if (error) {
      showMessage(error.message, true);
      return;
    }
    if (data.session) {
      await loadAccount();
    } else {
      showMessage("Акаунт створено. Перевір пошту та підтвердь email. Після підтвердження заявка матиме статус очікування схвалення ментора.");
    }
  });

  async function initializeAccount() {
    const params = new URLSearchParams(window.location.search);
    let githubLinkResult = null;

    if (params.get("github_link") === "1") {
      params.delete("github_link");
      const query = params.toString();
      window.history.replaceState({}, document.title,
        window.location.pathname + (query ? "?" + query : "") + window.location.hash);

      const { data: { session }, error: sessionError } = await supabase.auth.getSession();
      if (sessionError || !session) {
        githubLinkResult = {
          message: "Не вдалося завершити підключення GitHub. Увійди в кабінет і спробуй ще раз.",
          isError: true
        };
      } else {
        const { data, error: syncError } = await supabase.functions.invoke("sync-github-identity");
        if (syncError) {
          githubLinkResult = {
            message: "GitHub авторизовано, але не вдалося зберегти прив'язку. " +
              "Онови сторінку або звернися до ментора. " + syncError.message,
            isError: true
          };
        } else {
          githubLinkResult = {
            message: "GitHub успішно підключено: @" + data.github_username,
            isError: false
          };
        }
      }
    }

    await loadAccount();
    if (githubLinkResult) {
      showMessage(githubLinkResult.message, githubLinkResult.isError);
    }
  }

  initializeAccount();
}
