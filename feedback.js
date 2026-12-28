/* Reader feedback row (PLAN-2027-Q1, task 12): one tap under a report or a book summary, Persian and English.
   No text box, no vote counts, no personal data. A vote is an event in GA4 ("feedback") and GoatCounter ("feedback-..."),
   with the page address and the name of the button. One vote per browser per page (localStorage). The row is built here,
   so a page without JavaScript shows nothing; the page only has to load this file. */
(function () {
  "use strict";
  if (document.querySelector(".fbk")) return;
  /* before the "follow us" box; the few reports without one: before the topic tags or the newer/older links */
  var follow = document.querySelector(".instagram-box"), at = follow ? follow.closest("section") || follow : document.querySelector("nav.tg, .story-nav");
  if (!at) return;
  var root = document.documentElement;
  if (["fa", "en"].indexOf((root.getAttribute("data-site-lang") || root.getAttribute("lang") || "fa").slice(0, 2)) < 0) return;   /* the other eight languages are built from the Persian page */
  var page = location.pathname.replace(/^\/+/, "").replace(/\.html$/, "") || "index";
  var L = /\.en$/.test(page) ? 1 : 0;   /* X.html is Persian only and X.en.html English only (SEO phase 1, 23 Dec 2026): so is this row */
  var KEY = "ditoman-fb:" + page;

  var Q = ["این گزارش چطور بود؟", "How was this report?"];
  var QB = ["این خلاصه چطور بود؟", "How was this summary?"];
  var MAIN = [["useful", "مفید بود", "Useful"], ["learned", "چیز تازه‌ای یاد گرفتم", "I learned something new"],
              ["clear", "روشن و خوانا بود", "Clear and readable"], ["incomplete", "ناقص بود", "Incomplete"], ["problem", "اشکال دارد", "Something is wrong"]];
  var MORE = [["problem-fact", "عدد یا منبع اشتباه", "Wrong number or source"], ["problem-writing", "نگارش", "Writing"],
              ["problem-photo", "عکس", "Photo"], ["problem-link", "لینک خراب", "Broken link"]];
  var W = ["کدام بخش؟", "Which part?"], T = ["ثبت شد، ممنون", "Recorded, thank you"];

  function row(list) {
    return list.map(function (b) {
      return '<button type="button" class="fbk-b" data-v="' + b[0] + '"' + (b[0] === "problem" ? ' aria-expanded="false" aria-controls="fbk-more"' : "") + ">" + b[1 + L] + "</button>";
    }).join("");
  }

  var css = document.createElement("style");
  css.textContent =
    ".fbk{border:1px solid #c9b9a6;border-radius:14px;background:#fffaf3;color:#192b26;padding:16px 18px;font-family:inherit}" +
    ".fbk p{margin:0 0 12px;font-weight:800;font-size:1rem;line-height:1.7;color:#192b26}" +
    ".fbk-r{display:flex;flex-wrap:wrap;gap:8px}.fbk [hidden]{display:none!important}" +
    ".fbk-b{min-height:44px;padding:8px 16px;border:1px solid #c9b9a6;border-radius:999px;background:#fff;color:#192b26;font:inherit;font-size:.92rem;font-weight:600;line-height:1.5;cursor:pointer}" +
    ".fbk-b:hover,.fbk-b[aria-expanded=true]{background:#FFD000;border-color:#090909;color:#090909}" +
    ".fbk-b:focus-visible{outline:3px solid #366d5b;outline-offset:2px}" +
    ".fbk-m{margin-top:14px;padding-top:14px;border-top:1px solid #e2d5c5}.fbk .fbk-t{margin:0}.fbk-t:focus{outline:none}" +
    "@media print{.fbk-s{display:none!important}}";
  document.head.appendChild(css);

  var sec = document.createElement("section");
  sec.className = "section fbk-s";
  sec.innerHTML = '<div class="container"><div class="fbk" role="group" aria-labelledby="fbk-q"><div class="fbk-ask"><p id="fbk-q">' + (/^book-/.test(page) ? QB : Q)[L] +
    '</p><div class="fbk-r">' + row(MAIN) + '</div><div class="fbk-m" id="fbk-more" hidden><p>' + W[L] + '</p><div class="fbk-r">' + row(MORE) +
    '</div></div></div><p class="fbk-t" role="status" tabindex="-1" hidden>' + T[L] + "</p></div></div>";
  at.parentNode.insertBefore(sec, at);

  var ask = sec.querySelector(".fbk-ask"), more = sec.querySelector(".fbk-m"), thanks = sec.querySelector(".fbk-t"), voted = false;
  function done(focus) { ask.hidden = true; thanks.hidden = false; if (focus) thanks.focus({ preventScroll: true }); }
  try { if (localStorage.getItem(KEY)) { voted = true; done(false); } } catch (e) {}

  /* GoatCounter's script loads late: keep the event until it is there, for at most 30 seconds (as on the home page) */
  function goat(name) {
    var tries = 0;
    (function send() {
      if (window.goatcounter && window.goatcounter.count) { try { window.goatcounter.count({ path: name, title: name, event: true }); } catch (e) {} }
      else if (++tries < 30) setTimeout(send, 1000);
    })();
  }

  sec.addEventListener("click", function (ev) {
    var b = ev.target.closest(".fbk-b"); if (!b || voted) return;
    var v = b.getAttribute("data-v");
    if (v === "problem") {   /* opens the second row; the vote is the choice made there */
      more.hidden = !more.hidden; b.setAttribute("aria-expanded", more.hidden ? "false" : "true"); return;
    }
    voted = true;
    try { localStorage.setItem(KEY, v); } catch (e) {}
    try { if (window.gtag) window.gtag("event", "feedback", { feedback_button: v, feedback_page: "/" + page + ".html", page_lang: L ? "en" : "fa" }); } catch (e) {}
    goat("feedback-" + v + "/" + page);
    done(true);
  });
})();
