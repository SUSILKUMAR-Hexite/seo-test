/* SearchuSEO default blog layout: the guide follows the reading position, share links, copy link, and "Listen to this article"
   with the browser's own voice (nothing is sent anywhere). No inline scripts, so it works under a strict Content-Security-Policy. */
(function () {
  "use strict";
  var doc = document, url = (doc.querySelector('link[rel="canonical"]') || {}).href || location.href;
  var title = (doc.querySelector("h1") || {}).textContent || doc.title;

  // share
  doc.querySelectorAll("[data-bl-share]").forEach(function (a) {
    var u = encodeURIComponent(url), t = encodeURIComponent(title.trim());
    a.href = a.getAttribute("data-bl-share") === "wa" ? "https://wa.me/?text=" + t + "%20" + u : "https://twitter.com/intent/tweet?url=" + u + "&text=" + t;
  });
  doc.querySelectorAll("[data-bl-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var done = function () { b.classList.add("ok"); b.setAttribute("aria-label", "Link copied"); setTimeout(function () { b.classList.remove("ok"); b.setAttribute("aria-label", "Copy link"); }, 2000); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () {}); else { window.prompt("Copy this link", url); }
    });
  });

  // the guide: highlight the section being read
  var links = [].slice.call(doc.querySelectorAll(".bl-toc a[href^='#']"));
  var targets = links.map(function (a) { return doc.getElementById(decodeURIComponent(a.hash.slice(1))); });
  if (links.length) {
    var mark = function (i) { links.forEach(function (a, j) { a.classList.toggle("on", i === j); if (i === j) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); }); };
    var queued = false;
    var spy = function () {   // the last section whose heading has passed the top third of the screen
      queued = false;
      var at = 0;
      targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top < window.innerHeight * 0.35) at = i; });
      mark(at);
    };
    window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(spy); } }, { passive: true });
    spy();
  }

  // listen with the browser's voice
  var card = doc.querySelector(".bl-listen"), btn = doc.querySelector("[data-bl-listen]");
  if (!card || !btn) return;
  if (!("speechSynthesis" in window) || !window.SpeechSynthesisUtterance) { card.hidden = true; return; }
  var synth = window.speechSynthesis, label = btn.querySelector("span"), state = "idle";
  var set = function (s) { state = s; label.textContent = s === "playing" ? "Pause" : s === "paused" ? "Resume" : "Play Audio"; btn.setAttribute("aria-pressed", s === "playing"); };
  var parts = function () {
    var el = doc.querySelector(".bl-content"), text = (title + ". " + (el ? el.innerText : "")).replace(/\s+/g, " ");
    var out = [], buf = "";
    text.split(/(?<=[.!?])\s+/).forEach(function (s) { if ((buf + " " + s).length > 220) { if (buf) out.push(buf); buf = s; } else buf = buf ? buf + " " + s : s; });
    if (buf) out.push(buf);
    return out;
  };
  btn.addEventListener("click", function () {
    if (state === "playing") { synth.pause(); set("paused"); return; }
    if (state === "paused") { synth.resume(); set("playing"); return; }
    synth.cancel();
    var lang = doc.documentElement.lang || "en", list = parts();
    list.forEach(function (p, i) {
      var u = new SpeechSynthesisUtterance(p); u.lang = lang; u.rate = 1;
      if (i === list.length - 1) u.onend = function () { set("idle"); };
      synth.speak(u);
    });
    set("playing");
  });
  window.addEventListener("pagehide", function () { synth.cancel(); });
})();
