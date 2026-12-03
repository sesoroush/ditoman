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
    fa: ["اشتراک‌گذاری", "کپی لینک", "لینک کپی شد", "این مطلب را با دیگران به اشتراک بگذارید"],
    en: ["Share", "Copy link", "Link copied", "Share this with others"],
    ar: ["مشاركة", "نسخ الرابط", "تم نسخ الرابط", "شارك هذا مع الآخرين"],
    zh: ["分享", "复制链接", "链接已复制", "与他人分享"],
    tr: ["Paylaş", "Bağlantıyı kopyala", "Bağlantı kopyalandı", "Bunu başkalarıyla paylaşın"],
    ru: ["Поделиться", "Копировать ссылку", "Ссылка скопирована", "Поделитесь с другими"],
    pt: ["Partilhar", "Copiar link", "Link copiado", "Partilhe com outras pessoas"],
    es: ["Compartir", "Copiar enlace", "Enlace copiado", "Compártelo con otras personas"],
    fr: ["Partager", "Copier le lien", "Lien copié", "Partagez-le avec d’autres"],
    de: ["Teilen", "Link kopieren", "Link kopiert", "Mit anderen teilen"]
  }[lang] || ["Share", "Copy link", "Link copied", "Share this with others"];

  var canon = document.querySelector('link[rel="canonical"]');
  var url = canon ? canon.href : location.href.split("#")[0];
  var og = document.querySelector('meta[property="og:title"]');
  var title = (og && og.content) || document.title;
  var u = encodeURIComponent(url), tx = encodeURIComponent(title);
  var nets = [
    ["WhatsApp", "https://wa.me/?text=" + tx + "%20" + u, "M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z M8.8 8.6c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.6l-.4.5c-.1.1-.2.3 0 .5.4.7 1 1.3 1.6 1.7.3.2.6.3.8.4.2.1.4 0 .5-.1l.6-.7c.2-.2.3-.2.6-.1l1.5.7c.3.1.4.2.4.4 0 .3-.1 1.1-.7 1.5-.5.4-1.4.6-2.4.2a8.6 8.6 0 0 1-4.6-4.2c-.4-.9-.4-1.8.1-2.6z"],
    ["Telegram", "https://t.me/share/url?url=" + u + "&text=" + tx, "M21 4 3 11l6 2 2 6 3-4 5 4z M9 13l9-7"],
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
    h += '<a class="shr-b" href="' + n[1] + '" target="_blank" rel="noopener noreferrer" translate="no">' + svg(n[2]) + "<span>" + n[0] + "</span></a>";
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
})();
