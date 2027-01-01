import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

(async () => {
  const cards = [...document.querySelectorAll(".module-card[data-module]")];
  if (!cards.length) return;
  function lockCard(card, message) {
    const link = card.querySelector(".module-link");
    if (!link) return;
    link.removeAttribute("href");
    link.setAttribute("aria-disabled", "true");
    link.textContent = "🔒 " + message;
    card.classList.add("is-locked");
  }
  try {
    const config = window.PORTAL_CONFIG || {};
    if (!config.supabaseUrl || !config.supabasePublishableKey) throw new Error("config");
    const supabase = createClient(config.supabaseUrl, config.supabasePublishableKey, {
      auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
    });
    const { data } = await supabase.auth.getSession();
    const token = data.session?.access_token;
    if (!token) {
      cards.forEach(card => lockCard(card, "Увійди до акаунта, щоб отримати доступ"));
      return;
    }
    const response = await fetch("https://de-mentor-gateway.data-engineering-mentor.workers.dev/access", {
      headers: { Authorization: "Bearer " + token },
      cache: "no-store"
    });
    if (!response.ok) {
      const message = response.status === 403 ? "Очікує схвалення ментора" : "Не вдалося перевірити доступ";
      cards.forEach(card => lockCard(card, message));
      return;
    }
    const state = await response.json();
    const unlockedThrough = state.role === "mentor" ? 12 : Number(state.unlockedThrough || 1);
    cards.forEach(card => {
      const number = Number(card.dataset.module);
      if (number > unlockedThrough) lockCard(card, "Спочатку заверши модуль " + (number - 1));
    });
  } catch {
    cards.forEach(card => lockCard(card, "Увійди та онови сторінку для перевірки доступу"));
  }
})();
