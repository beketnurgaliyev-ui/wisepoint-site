(function () {
  "use strict";

  var yearNode = document.getElementById("year");
  if (yearNode) yearNode.textContent = new Date().getFullYear();

  var header = document.querySelector(".site-header");
  var menuButton = document.querySelector(".menu-toggle");
  var nav = document.querySelector(".main-nav");

  if (header) {
    window.addEventListener("scroll", function () {
      header.classList.toggle("scrolled", window.scrollY > 10);
    }, { passive: true });
  }

  if (menuButton && nav) {
    menuButton.addEventListener("click", function () {
      var open = menuButton.getAttribute("aria-expanded") === "true";
      menuButton.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("open");
        menuButton.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* --- Аналитика: счетчики загружаются, если посетитель не отключил статистику --- */
  var analytics = window.WP_ANALYTICS || null;
  var CONSENT_KEY = "wp_analytics_consent";
  var analyticsLoaded = false;
  var banner = document.getElementById("consent-banner");

  function readConsent() {
    try { return window.localStorage.getItem(CONSENT_KEY); } catch (e) { return null; }
  }
  function saveConsent(value) {
    try { window.localStorage.setItem(CONSENT_KEY, value); } catch (e) { /* хранилище недоступно */ }
  }

  function loadAnalytics() {
    if (analyticsLoaded || !analytics) return;
    analyticsLoaded = true;
    if (analytics.gtag) {
      /* Тег Google — код из интерфейса Google Analytics */
      var tag = document.createElement("script");
      tag.async = true;
      tag.src = "https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(analytics.gtag);
      document.head.appendChild(tag);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
    }
    if (analytics.metrika) {
      /* Яндекс Метрика — код из интерфейса Метрики, Вебвизор выключен */
      var id = analytics.metrika;
      window.WP_METRIKA_ID = id;
      (function (m, e, t, r, i, k, a) {
        m[i] = m[i] || function () { (m[i].a = m[i].a || []).push(arguments); };
        m[i].l = 1 * new Date();
        for (var j = 0; j < document.scripts.length; j++) { if (document.scripts[j].src === r) { return; } }
        k = e.createElement(t); a = e.getElementsByTagName(t)[0]; k.async = 1; k.src = r; a.parentNode.insertBefore(k, a);
      })(window, document, "script", "https://mc.yandex.ru/metrika/tag.js?id=" + id, "ym");
      window.ym(id, "init", { ssr: true, clickmap: true, ecommerce: "dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce: true, trackLinks: true });
    }
  }

  function clearAnalyticsCookies() {
    var host = window.location.hostname;
    var domains = ["", "; domain=" + host, "; domain=." + host.replace(/^www\./, "")];
    document.cookie.split(";").forEach(function (pair) {
      var name = pair.split("=")[0].trim();
      if (!/^(_ga|_gid|_gat|_gcl|_ym|yandexuid|ymex|yabs-sid)/.test(name)) return;
      domains.forEach(function (domain) {
        document.cookie = name + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + domain;
      });
    });
  }

  /* Статистика включена по умолчанию; посетитель может отключить ее в уведомлении
     или в «Настройках cookie». Значения в хранилище: "ack", "granted", "denied". */
  if (analytics) {
    if (readConsent() !== "denied") loadAnalytics();
  }
  if (analytics && banner) {
    var syncButtons = function () {
      var off = readConsent() === "denied";
      banner.querySelector('[data-consent="denied"]').hidden = off;
      banner.querySelector('[data-consent="granted"]').hidden = !off;
    };
    syncButtons();
    if (!readConsent()) banner.hidden = false;

    banner.querySelectorAll("[data-consent]").forEach(function (button) {
      button.addEventListener("click", function () {
        var choice = button.getAttribute("data-consent");
        var wasOff = readConsent() === "denied";
        banner.hidden = true;
        if (choice === "ack") {
          /* «Понятно» только закрывает уведомление и не меняет сделанный выбор */
          if (!wasOff) saveConsent("ack");
        } else if (choice === "granted") {
          saveConsent("granted");
          loadAnalytics();
        } else {
          saveConsent("denied");
          clearAnalyticsCookies();
          /* счетчики уже работали на этой странице — перезагрузка их выключит */
          if (analyticsLoaded) window.location.reload();
        }
        syncButtons();
      });
    });
    document.querySelectorAll("[data-consent-open]").forEach(function (button) {
      button.addEventListener("click", function () {
        syncButtons();
        banner.hidden = false;
        var first = banner.querySelector("[data-consent]:not([hidden])");
        if (first) first.focus();
      });
    });
  }

  /* --- Цели аналитики: срабатывают, только если счетчики подключены --- */
  function track(goal, params) {
    try {
      if (typeof window.gtag === "function") window.gtag("event", goal, params || {});
      if (typeof window.ym === "function" && window.WP_METRIKA_ID) window.ym(window.WP_METRIKA_ID, "reachGoal", goal, params || {});
    } catch (e) { /* аналитика не должна ломать сайт */ }
  }
  document.addEventListener("click", function (event) {
    var link = event.target.closest ? event.target.closest("a[href]") : null;
    if (!link) return;
    var href = link.getAttribute("href") || "";
    if (href.indexOf("tel:") === 0) track("click_phone");
    else if (href.indexOf("mailto:") === 0) track("click_email");
    else if (href.indexOf("wa.me") !== -1) track("click_whatsapp");
  });

  /* --- Форма заявки --- */
  var dialog = document.getElementById("contact-dialog");
  var dialogTitle = document.getElementById("dialog-title");
  var requestTopic = document.getElementById("request-topic");
  var diagnosticForm = document.getElementById("diagnostic-form");
  var language = (document.documentElement.lang || "ru").split("-")[0];

  var formCopy = {
    ru: {
      topic: "Финансовая диагностика",
      title: "Заявка на финансовую диагностику",
      intro: "Здравствуйте! Хочу оставить заявку на финансовую диагностику бизнеса.",
      introTopic: "Здравствуйте! Хочу обсудить задачу с Wisepoint Advisory.",
      labels: { topic: "Тема", name: "Имя", company: "Компания", phone: "Телефон", message: "Задача", page: "Страница" }
    },
    kk: {
      topic: "Қаржылық диагностика",
      title: "Қаржылық диагностикаға өтінім",
      intro: "Сәлеметсіз бе! Бизнеске қаржылық диагностика жүргізуге өтінім қалдырғым келеді.",
      introTopic: "Сәлеметсіз бе! Wisepoint Advisory-мен міндетімді талқылағым келеді.",
      labels: { topic: "Тақырып", name: "Аты-жөні", company: "Компания", phone: "Телефон", message: "Міндет", page: "Бет" }
    },
    en: {
      topic: "Finance requirements discussion",
      title: "Tell us about your finance requirements",
      intro: "Hello! I would like to discuss finance support for our business in Kazakhstan.",
      introTopic: "Hello! I would like to discuss finance support for our business in Kazakhstan.",
      labels: { topic: "Topic", name: "Name", company: "Company", phone: "Phone", message: "Requirements", page: "Page" }
    },
    zh: {
      topic: "财务需求沟通",
      title: "告诉我们您的财务需求",
      intro: "您好！我想咨询在哈萨克斯坦的企业财务支持服务。",
      introTopic: "您好！我想咨询在哈萨克斯坦的企业财务支持服务。",
      labels: { topic: "主题", name: "姓名", company: "公司", phone: "电话", message: "需求", page: "页面" }
    }
  };
  var activeCopy = formCopy[language] || formCopy.ru;

  if (dialog && diagnosticForm && requestTopic) {
    document.querySelectorAll("[data-topic]").forEach(function (button) {
      button.addEventListener("click", function (event) {
        event.preventDefault();
        var topic = button.dataset.topic || activeCopy.topic;
        if (dialogTitle) dialogTitle.textContent = button.dataset.dialogTitle || activeCopy.title;
        requestTopic.value = topic;
        if (typeof dialog.showModal === "function") dialog.showModal();
        else dialog.setAttribute("open", "");
        track("form_open", { topic: topic });
      });
    });

    dialog.querySelectorAll(".dialog-close").forEach(function (button) {
      button.addEventListener("click", function () { dialog.close(); });
    });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });

    diagnosticForm.addEventListener("submit", function (event) {
      event.preventDefault();
      var value = function (id) { var node = document.getElementById(id); return node ? node.value.trim() : ""; };
      var name = value("client-name");
      var company = value("client-company");
      var phone = value("client-phone");
      var message = value("client-message");
      var isDefaultTopic = requestTopic.value === activeCopy.topic;
      var lines = [
        isDefaultTopic ? activeCopy.intro : activeCopy.introTopic,
        activeCopy.labels.topic + ": " + requestTopic.value,
        activeCopy.labels.name + ": " + name,
        activeCopy.labels.company + ": " + company,
        activeCopy.labels.phone + ": " + phone
      ];
      if (message) lines.push(activeCopy.labels.message + ": " + message);
      lines.push(activeCopy.labels.page + ": " + window.location.pathname);
      track("lead_form_submit", { topic: requestTopic.value });
      window.open("https://wa.me/77778118556?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
    });
  }

  /* --- Появление блоков при прокрутке --- */
  var observer = "IntersectionObserver" in window
    ? new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08 })
    : null;
  document.querySelectorAll(".reveal").forEach(function (node) {
    if (observer) observer.observe(node);
    else node.classList.add("visible");
  });
})();
