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

  async function loadAccount() {
    clearMessage();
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
      .select("display_name, role, approval_status, rejection_reason")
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

  loadAccount();
}
