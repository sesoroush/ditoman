/* Ditoman share bar (stage B, 3 Dec 2026): under every article, report, lesson and book summary.
   The phone's own share sheet where the browser has one (Web Share API), plus WhatsApp, Telegram, X, LinkedIn
   and "copy link". No sign-up and no tracking: every button opens the network's own public share address with
   this page's canonical URL and title. Pages are recognised by their structured data (Article). */
(function () {
  var ld = Array.prototype.some.call(document.querySelectorAll('script[type="application/ld+json"]'), function (s) {
    return /"@type"\s*:\s*"(Article|NewsArticle|BlogPosting)"/.test(s.textContent);
  });
  if (!ld || document.querySelector(".shr")) return;

  var root = document.documentElement;
  var lang = (root.getAttribute("data-site-lang") || root.getAttribute("lang") || "fa").slice(0, 2);
  var L = {
    fa: ["اشتراک‌گذاری", "کپی لینک", "لینک کپی شد", "این مطلب را با دیگران به اشتراک بگذارید", "ایمیل", "پیامک", "دانلود PDF", "دانلود این گزارش به‌صورت PDF"],
    en: ["Share", "Copy link", "Link copied", "Share this with others", "Email", "SMS", "Download PDF", "Download this report as a PDF (Persian)"],
    ar: ["مشاركة", "نسخ الرابط", "تم نسخ الرابط", "شارك هذا مع الآخرين", "البريد الإلكتروني", "رسالة نصية"],
    zh: ["分享", "复制链接", "链接已复制", "与他人分享", "电子邮件", "短信"],
    tr: ["Paylaş", "Bağlantıyı kopyala", "Bağlantı kopyalandı", "Bunu başkalarıyla paylaşın", "E-posta", "SMS"],
    ru: ["Поделиться", "Копировать ссылку", "Ссылка скопирована", "Поделитесь с другими", "Эл. почта", "SMS"],
    pt: ["Partilhar", "Copiar link", "Link copiado", "Partilhe com outras pessoas", "E-mail", "SMS"],
    es: ["Compartir", "Copiar enlace", "Enlace copiado", "Compártelo con otras personas", "Correo", "SMS"],
    fr: ["Partager", "Copier le lien", "Lien copié", "Partagez-le avec d’autres", "E-mail", "SMS"],
    de: ["Teilen", "Link kopieren", "Link kopiert", "Mit anderen teilen", "E-Mail", "SMS"]
  }[lang] || ["Share", "Copy link", "Link copied", "Share this with others", "Email", "SMS"];

  var canon = document.querySelector('link[rel="canonical"]');
  var url = canon ? canon.href : location.href.split("#")[0];
  var og = document.querySelector('meta[property="og:title"]');
  var title = (og && og.content) || document.title;
  var u = encodeURIComponent(url), tx = encodeURIComponent(title);
  var nets = [
    ["WhatsApp", "https://wa.me/?text=" + tx + "%20" + u, "M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z M8.8 8.6c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.6l-.4.5c-.1.1-.2.3 0 .5.4.7 1 1.3 1.6 1.7.3.2.6.3.8.4.2.1.4 0 .5-.1l.6-.7c.2-.2.3-.2.6-.1l1.5.7c.3.1.4.2.4.4 0 .3-.1 1.1-.7 1.5-.5.4-1.4.6-2.4.2a8.6 8.6 0 0 1-4.6-4.2c-.4-.9-.4-1.8.1-2.6z"],
    ["Telegram", "https://t.me/share/url?url=" + u + "&text=" + tx, "M21 4 3 11l6 2 2 6 3-4 5 4z M9 13l9-7"],
    ["Email", "mailto:?subject=" + tx + "&body=" + tx + "%0A%0A" + u, "M4 6h16v12H4z M4 7l8 6 8-6"],
    ["SMS", "sms:?&body=" + tx + "%20" + u, "M4 5h16v11H9l-5 4z M8 10h8 M8 13h5"],
    ["X", "https://x.com/intent/post?url=" + u + "&text=" + tx, "M4 4l16 16M20 4 4 20"],
    ["LinkedIn", "https://www.linkedin.com/sharing/share-offsite/?url=" + u, "M4 9h4v11H4z M6 4.5a2 2 0 1 0 0 .1 M10 9h4v1.6c.6-1 1.8-1.8 3.4-1.8 2.6 0 3.6 1.7 3.6 4.4V20h-4v-6c0-1.4-.4-2.4-1.7-2.4s-1.9 1-1.9 2.4v6h-3.4z"]
  ];
  var svg = function (d) {
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  };

  var bar = document.createElement("aside");
  bar.className = "shr";
  bar.setAttribute("aria-label", L[0]);
  var h = '<p class="shr-h">' + L[3] + "</p><div class=\"shr-row\">";
  if (navigator.share) h += '<button type="button" class="shr-b shr-native">' + svg("M12 3v12M7 8l5-5 5 5M5 14v5h14v-5") + "<span>" + L[0] + "</span></button>";
  nets.forEach(function (n) {
    h += '<a class="shr-b" href="' + n[1] + '" target="_blank" rel="noopener noreferrer" translate="no">' + svg(n[2]) + "<span>" + (n[0] === "Email" ? L[4] : n[0] === "SMS" ? L[5] : n[0]) + "</span></a>";
  });
  h += '<button type="button" class="shr-b shr-copy">' + svg("M9 9h11v11H9z M5 15H4V4h11v1") + "<span>" + L[1] + "</span></button></div>";
  bar.innerHTML = h;

  var copy = bar.querySelector(".shr-copy");
  copy.addEventListener("click", function () {
    var done = function () {
      copy.querySelector("span").textContent = L[2];
      setTimeout(function () { copy.querySelector("span").textContent = L[1]; }, 2200);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () {});
    else {
      var t = document.createElement("textarea"); t.value = url; document.body.appendChild(t); t.select();
      try { document.execCommand("copy"); done(); } catch (e) {}
      t.remove();
    }
  });
  var nat = bar.querySelector(".shr-native");
  if (nat) nat.addEventListener("click", function () { navigator.share({ title: title, url: url }).catch(function () {}); });

  // under the article: before the newer/older story links, or the follow box, or at the end of the main content
  var anchor = document.querySelector(".story-nav") || document.querySelector(".instagram-box") && document.querySelector(".instagram-box").closest("section");
  var main = document.querySelector("main") || document.body;
  if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(bar, anchor);
  else main.appendChild(bar);

  // ---- floating share button (always reachable while scrolling) and the PDF download at the top ----
  var css = document.createElement("style");
  css.textContent =
    ".shr-fab{position:fixed;z-index:60;inset-inline-end:14px;bottom:18px;display:none}" +
    ".shr-fab.on{display:block}" +
    ".shr-fab>button{width:52px;height:52px;border-radius:50%;border:0;background:#FFD000;color:#090909;box-shadow:0 4px 16px rgba(0,0,0,.28);cursor:pointer;display:grid;place-items:center;padding:0}" +
    ".shr-fab>button svg{width:24px;height:24px}" +
    ".shr-fab>button:focus-visible{outline:3px solid #090909;outline-offset:3px}" +
    ".shr-sheet{position:absolute;inset-inline-end:0;bottom:62px;width:min(280px,calc(100vw - 28px));background:#fffaf2;border:1px solid #d9cbb9;border-radius:16px;box-shadow:0 10px 34px rgba(0,0,0,.28);padding:10px;display:none}" +
    ".shr-fab.open .shr-sheet{display:block}" +
    ".shr-sheet a,.shr-sheet button{display:flex;align-items:center;gap:10px;width:100%;min-height:44px;padding:0 12px;border:0;background:none;border-radius:10px;color:#090909;font:inherit;font-size:.95rem;text-align:start;text-decoration:none;cursor:pointer}" +
    ".shr-sheet a:hover,.shr-sheet button:hover,.shr-sheet a:focus-visible,.shr-sheet button:focus-visible{background:#f1e6d3;outline:none}" +
    ".shr-sheet svg{width:20px;height:20px;flex:none}" +
    ".shr-sheet .shr-h2{margin:2px 12px 6px;font-size:.8rem;color:#5b524a}" +
    ".pdfdl{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:6px 0 14px;padding:0 18px;border-radius:999px;background:#090909;color:#fff !important;text-decoration:none;font-weight:600;font-size:.95rem}" +
    ".pdfdl svg{width:18px;height:18px}.pdfdl:hover,.pdfdl:focus-visible{background:#FFD000;color:#090909 !important;outline:none}" +
    "@media print{.shr-fab,.pdfdl{display:none !important}}";
  document.head.appendChild(css);

  var fab = document.createElement("div");
  fab.className = "shr-fab";
  var sh = '<button type="button" aria-haspopup="true" aria-expanded="false" aria-label="' + L[0] + '">' + svg("M18 8a3 3 0 1 0 0-.1 M6 15a3 3 0 1 0 0-.1 M18 21a3 3 0 1 0 0-.1 M8.6 13.5l6.8 4 M15.4 6.5l-6.8 4") + "</button>";
  sh += '<div class="shr-sheet" role="menu"><p class="shr-h2">' + L[3] + "</p>";
  if (navigator.share) sh += '<button type="button" class="f-native">' + svg("M12 3v12M7 8l5-5 5 5M5 14v5h14v-5") + "<span>" + L[0] + "</span></button>";
  nets.forEach(function (n) {
    sh += '<a href="' + n[1] + '" target="_blank" rel="noopener noreferrer" translate="no">' + svg(n[2]) + "<span>" + (n[0] === "Email" ? L[4] : n[0] === "SMS" ? L[5] : n[0]) + "</span></a>";
  });
  sh += '<button type="button" class="f-copy">' + svg("M9 9h11v11H9z M5 15H4V4h11v1") + "<span>" + L[1] + "</span></button></div>";
  fab.innerHTML = sh;
  document.body.appendChild(fab);
  var fb = fab.querySelector("button");
  var setOpen = function (o) { fab.classList.toggle("open", o); fb.setAttribute("aria-expanded", o ? "true" : "false"); };
  fb.addEventListener("click", function (e) { e.stopPropagation(); setOpen(!fab.classList.contains("open")); });
  document.addEventListener("click", function (e) { if (!fab.contains(e.target)) setOpen(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { setOpen(false); fb.focus(); } });
  var fcopy = fab.querySelector(".f-copy");
  fcopy.addEventListener("click", function () {
    var done = function () { fcopy.querySelector("span").textContent = L[2]; setTimeout(function () { fcopy.querySelector("span").textContent = L[1]; setOpen(false); }, 1400); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () {});
    else copy.click();
  });
  var fnat = fab.querySelector(".f-native");
  if (fnat) fnat.addEventListener("click", function () { setOpen(false); navigator.share({ title: title, url: url }).catch(function () {}); });
  var onScroll = function () { fab.classList.toggle("on", window.scrollY > 260); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // PDF: shown only if the slug is listed in pdf/index.json (written by scripts/make_pdf.py).
  // One small list instead of probing pdf/<slug>.pdf, so pages without a PDF make no 404 request.
  // A new PDF is served from the media site (scripts/pdf_media.py): its own list, published together with the files,
  // says which it holds. Without an answer the button keeps the address on ditoman.com.
  // Browsers ignore the "download" name of a file on another site and would open it over the page. So the file is fetched
  // and saved under its Persian name. On an iPhone or iPad, and inside an app (Telegram, Instagram ...), where saving
  // this way is not reliable, the PDF opens at its own address, in a new tab where there are tabs.
  var ua = navigator.userAgent, app = /; wv\)|Telegram|Instagram|FBA[NV]|Line\/|Twitter/i.test(ua) || !!window.TelegramWebviewProxy;
  var ios = /iP(hone|ad|od)/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  function save(ev, a, nm) {
    if (a.host === location.host || ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.button) return;   // on this site the browser does it itself
    if (app || ios || !window.URL || !URL.createObjectURL) { if (!app) a.target = "_blank"; a.rel = "noopener"; return; }
    ev.preventDefault();
    if (a.getAttribute("aria-busy")) return;
    a.setAttribute("aria-busy", "true"); a.style.opacity = ".6";
    var done = function () { a.removeAttribute("aria-busy"); a.style.opacity = ""; };
    var get = function (u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) { if (b.size < 1000) throw 0; return b; }); };
    get(a.href).catch(function () { return get("pdf/" + m[1] + ".pdf"); }).then(function (b) {   // the copy on this site, while there is one
      var t = document.createElement("a"), o = URL.createObjectURL(b);
      t.href = o; t.download = nm; document.body.appendChild(t); t.click(); t.remove();
      setTimeout(function () { URL.revokeObjectURL(o); }, 60000); done();
    }).catch(function () { done(); location.href = a.href; });
  }
  var m = location.pathname.match(/\/([^\/]+)\.html$/);
  if (m && !/\.(en|ar|zh|tr|ru|pt|es|fr|de)$/.test(m[1]) && lang === "fa") {
    var pdf = "pdf/" + m[1] + ".pdf";
    var bases = window.ditomanMedia || [], ask = bases.map(function (b) {
      return fetch(b + "pdf/index.json").then(function (r) { return r.ok ? r.json() : []; }).then(function (l) {
        return Array.isArray(l) && l.indexOf(m[1]) >= 0 ? b + pdf : "";
      }).catch(function () { return ""; });
    });
    var far = Promise.all(ask).then(function (x) { return x.filter(Boolean)[0] || ""; });
    fetch("pdf/index.json").then(function (r) { return r.ok ? r.json() : []; }).then(function (list) {
      if (!Array.isArray(list) || list.indexOf(m[1]) < 0) return;
      var nm = "دیتومان - " + title.replace(/\s*[|\-–]\s*دیتومان.*$/, "").replace(/[^\p{L}\p{N}\s._-]/gu, " ").replace(/\s+/g, " ").trim().slice(0, 90) + ".pdf";
      var a = document.createElement("a");
      a.className = "pdfdl"; a.href = pdf; a.setAttribute("download", nm); a.title = L[7];
      a.innerHTML = svg("M12 3v12M7 11l5 5 5-5M5 20h14") + "<span>" + L[6] + "</span>";
      var sub = document.querySelector("p.subtitle[lang=fa]") || document.querySelector("p.subtitle") || document.querySelector("h1");
      if (sub && sub.parentNode) sub.parentNode.insertBefore(a, sub.nextSibling);
      var row = bar.querySelector(".shr-row");
      if (row) { var b2 = a.cloneNode(true); b2.className = "shr-b"; b2.removeAttribute("title"); row.insertBefore(b2, row.firstChild); }
      var sheet = fab.querySelector(".shr-sheet"), b3 = a.cloneNode(true); b3.className = ""; b3.removeAttribute("title");
      sheet.insertBefore(b3, sheet.children[1]);
      var all = [a, b2, b3].filter(Boolean);
      far.then(function (x) { if (x) all.forEach(function (e) { e.href = x; }); });
      all.forEach(function (e) { e.addEventListener("click", function (ev) { save(ev, e, nm); }); });
    }).catch(function () {});
  }
})();
