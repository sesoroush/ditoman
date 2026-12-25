/* Ditoman "all sections" menu: a full-screen panel on phones and tablets, a dropdown of columns on wider screens. */
(function () {
  var btn = document.getElementById("menuBtn");
  var panel = document.getElementById("menuPanel");
  if (!btn || !panel) return;

  // the panel opens on the side of its button, below the black bar; theme.css reads both distances
  function place() {
    var b = btn.getBoundingClientRect(), bar = btn.closest(".hd2-bar") || btn;
    var rtl = getComputedStyle(panel.parentNode).direction === "rtl", w = document.documentElement.clientWidth;
    panel.style.setProperty("--mp-x", Math.max(0, Math.round(rtl ? w - b.right : b.left)) + "px");
    panel.style.setProperty("--mp-top", Math.max(0, Math.round(bar.getBoundingClientRect().bottom)) + "px");
  }
  window.addEventListener("resize", function () { if (btn.getAttribute("aria-expanded") === "true") place(); });

  function setOpen(open) {
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    document.body.classList.toggle("menu-open", open);
    if (open) {
      place();   // after the page scrollbar is gone, so the button is measured where it stays
      panel.hidden = false;
      requestAnimationFrame(function () { panel.classList.add("show"); });
      var first = panel.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    } else {
      panel.classList.remove("show");
      setTimeout(function () { if (!panel.classList.contains("show")) panel.hidden = true; }, 220);
    }
  }

  btn.addEventListener("click", function () {
    setOpen(btn.getAttribute("aria-expanded") !== "true");
  });

  panel.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false);
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && btn.getAttribute("aria-expanded") === "true") {
      setOpen(false);
      btn.focus();
    }
  });

  // a click outside the open menu closes it (the dropdown on wide screens does not cover the page)
  document.addEventListener("click", function (e) {
    if (btn.getAttribute("aria-expanded") === "true" && !panel.contains(e.target) && !btn.contains(e.target)) setOpen(false);
  });

  /* Homepage: highlight the section currently on screen in the desktop menu. */
  var links = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  if (!links.length || !("IntersectionObserver" in window)) return;
  var map = {};
  links.forEach(function (a) {
    var s = document.querySelector(a.getAttribute("href"));
    if (s) map[s.id] = a;
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting && map[en.target.id]) {
        links.forEach(function (a) { a.classList.remove("active"); });
        map[en.target.id].classList.add("active");
      }
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
})();

// The living sky in the logo (Master V4.0, 4 Dec 2026). Only the background behind the lines inside the circle changes; the
// letters, the ring and the lines stay white. Six states by the visitor's local hour. Without JavaScript the disc stays black.
(function () {
  var html = document.documentElement;
  if (!document.querySelector(".lg-sky")) return;
  var BANDS = [[5, "night"], [7, "dawn"], [11, "morning"], [16, "noon"], [19, "sunset"], [21, "dusk"], [24, "night"]];
  // Occasion colours (Muharram, Nowruz ...) are prepared but switched off: they need a calendar the manager approved.
  // When enabled, a state name from the approved calendar is returned here and wins over the hour.
  function occasion() { return null; }

  function hourIn(tz) {
    try {
      var h = Number(new Intl.DateTimeFormat("en-GB", { hour: "numeric", hourCycle: "h23", timeZone: tz }).format(new Date()));
      return isNaN(h) ? null : h % 24;
    } catch (e) { return null; }
  }
  function localHour() {
    var tz = null;
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
    var h = tz ? hourIn(tz) : null;
    if (h === null) h = hourIn("Europe/Lisbon");        // an invalid or missing zone falls back to Lisbon
    if (h === null) h = new Date().getUTCHours();       // and, as a last resort, to UTC
    return h;
  }
  function stateFor(h) {
    for (var i = 0; i < BANDS.length; i++) if (h < BANDS[i][0]) return BANDS[i][1];
    return "night";
  }
  function apply() {
    var s = occasion() || stateFor(localHour());
    if (html.getAttribute("data-sky") !== s) html.setAttribute("data-sky", s);
  }
  apply();
  setInterval(apply, 60000);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) apply(); });
})();
