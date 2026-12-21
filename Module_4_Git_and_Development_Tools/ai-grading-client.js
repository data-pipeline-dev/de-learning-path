/* Client bridge: sends answers to the Apps Script web app and receives AI feedback. */
(function () {
  const ENDPOINT = "https://script.google.com/macros/s/AKfycbyQHXbQHBKKQXZNDZhzJaixdNdlrvDYSStV-n3V3-z6GK7TKiqXGAOmAiQJ4uOY8iwX/exec";
  window.DEMAiGrader = {
    submit: function (payload) {
      return new Promise(function (resolve, reject) {
        const frame = document.createElement("iframe");
        const form = document.createElement("form");
        const frameName = "demAiGrade_" + Date.now() + "_" + Math.random().toString(36).slice(2);
        let settled = false;
        frame.name = frameName;
        frame.title = "AI-перевірка відповіді";
        frame.style.display = "none";
        form.method = "POST";
        form.action = ENDPOINT;
        form.target = frameName;
        form.style.display = "none";
        const field = document.createElement("input");
        field.type = "hidden";
        field.name = "payload";
        field.value = JSON.stringify(payload);
        form.appendChild(field);

        function cleanup() {
          window.removeEventListener("message", onMessage);
          if (form.parentNode) form.parentNode.removeChild(form);
          if (frame.parentNode) frame.parentNode.removeChild(frame);
          clearTimeout(timeout);
        }
        function finish(fn, value) {
          if (settled) return;
          settled = true;
          cleanup();
          fn(value);
        }
        function onMessage(event) {
          if (event.source !== frame.contentWindow || !event.data || event.data.type !== "dem-ai-grade") return;
          const result = event.data.payload;
          if (result && result.ok) finish(resolve, result);
          else finish(reject, new Error(result && result.error ? result.error : "AI-перевірка не вдалася."));
        }
        const timeout = setTimeout(function () {
          finish(reject, new Error("Сервер не відповів протягом 120 секунд. Спробуй ще раз."));
        }, 120000);
        window.addEventListener("message", onMessage);
        document.body.appendChild(frame);
        document.body.appendChild(form);
        form.submit();
      });
    }
  };
})();
