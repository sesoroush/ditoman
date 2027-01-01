/* Reading progress on lesson pages, kept in this browser only (localStorage "ditoman-learn": d = lessons read, l = last opened).
   No account, no server, no tracking. learn-hub.js shows it on learn.html. Persian and English pages only. */
(function () {
  "use strict";
  var m = /\/lesson(\d{2,3})(\.en)?(?:\.html)?$/.exec(location.pathname);
  if (!m) return;
  var n = +m[1], en = !!m[2], KEY = "ditoman-learn", TOTAL = 100;
  var T = en
    ? ["I have read this lesson", "Read", " of 100 lessons read", "Saved on this device only", "See my path"]
    : ["این درس را خواندم", "خوانده شد", " درس از ۱۰۰ درس را خوانده‌اید", "فقط روی همین دستگاه ذخیره می‌شود", "دیدن مسیر من"];
  function num(x) { return en ? "" + x : ("" + x).replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }); }
  function load() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY)) || {};
      return { d: (Array.isArray(v.d) ? v.d : []).filter(function (x, i, a) { return x >= 1 && x <= TOTAL && a.indexOf(x) === i; }), l: +v.l || 0 };
    } catch (e) { return null; }
  }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch (e) { return false; } }
  var st = load();
  if (!st) return;                       // storage is off: the lesson works as before
  st.l = n;
  if (!save(st)) return;
  var list = document.querySelector(".quiz-list");
  if (!list) return;
  var box = document.createElement("div"), b = document.createElement("button"), note = document.createElement("small");
  box.className = "lz-done";
  b.type = "button";
  box.appendChild(b); box.appendChild(note);
  list.parentNode.insertBefore(box, list.nextSibling);
  function draw() {
    var on = st.d.indexOf(n) > -1;
    b.textContent = on ? "✓ " + T[1] : T[0];
    b.setAttribute("aria-pressed", on);
    note.textContent = (st.d.length ? num(st.d.length) + T[2] + " · " : "") + T[3] + (st.d.length ? " · " : "");
    if (st.d.length) {
      var a = document.createElement("a");
      a.href = en ? "learn.en.html" : "learn.html"; a.textContent = T[4];
      note.appendChild(a);
    }
  }
  b.addEventListener("click", function () {
    st = load() || st;
    var i = st.d.indexOf(n);
    if (i > -1) st.d.splice(i, 1); else st.d.push(n);
    st.l = n; save(st); draw();
  });
  draw();
})();
