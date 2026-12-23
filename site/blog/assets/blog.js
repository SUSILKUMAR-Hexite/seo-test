/* SearchuSEO default blog layout: the guide follows the reading position, share links, copy link, and "Listen to this article"
   with the browser's own voice (nothing is sent anywhere). No inline scripts, so it works under a strict Content-Security-Policy. */
(function () {
  // Where this visit came from: the referring site and tagged-link parameters (utm_*, ad-click ids), kept for the visit (sessionStorage).
  function visitSource() {
    var q = location.search.slice(1).split("&").filter(function (x) { return /^(utm_(source|medium|campaign)|gclid|msclkid|gbraid|wbraid|dclid|fbclid|igshid|li_fat_id|ttclid)=/.test(x); }).join("&");
    var r = document.referrer || "", h = ""; try { h = r ? new URL(r).host : ""; } catch (e) { /* bad referrer */ }
    var s = null; try { s = JSON.parse(sessionStorage.getItem("sus_src") || "null"); } catch (e) { /* storage blocked */ }
    if (!s || q || (h && h !== location.host)) { s = { r: r, q: q }; try { sessionStorage.setItem("sus_src", JSON.stringify(s)); } catch (e) { /* storage blocked */ } }
    return s;
  }
  try { visitSource(); } catch (e) { /* never break the page */ }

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

  // the Enquire Now form of the built-in blog: checked here and on the server, sent as JSON, answered in place
  doc.querySelectorAll("form[data-bl-enquiry]").forEach(function (f) {
    var msg = f.querySelector(".bl-enq-msg"), btn = f.querySelector("button[type=submit]");
    var rules = {
      name: function (v) { return v.trim() ? "" : "Please enter your name."; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? "" : "Please enter a valid email address."; },
      phone: function (v) { var n = v.replace(/\D/g, "").length; return n >= 10 && n <= 13 ? "" : "Please enter a valid phone number."; }
    };
    var show = function (inp, text) {
      var err = inp.closest("label").querySelector(".err");
      inp.setAttribute("aria-invalid", text ? "true" : "false");
      if (err) { err.textContent = text; err.hidden = !text; }
    };
    Object.keys(rules).forEach(function (k) { var inp = f.elements[k]; if (inp) inp.addEventListener("input", function () { show(inp, ""); }); });
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var bad = null;
      Object.keys(rules).forEach(function (k) { var inp = f.elements[k], t = inp ? rules[k](inp.value) : ""; if (inp) show(inp, t); if (t && !bad) bad = inp; });
      if (bad) { bad.focus(); return; }
      var data = {};
      ["name", "email", "phone", "courseOfInterest", "blogSlug", "website"].forEach(function (k) { if (f.elements[k]) data[k] = f.elements[k].value; });
      data.pageUrl = location.href.split("#")[0];  // the article the enquiry came from (a form on the member's own site)
      var h1 = doc.querySelector("h1"); data.postTitle = h1 ? h1.textContent.trim() : doc.title;
      var src = visitSource(); data.ref = src.r || ""; data.utm = src.q || "";  // where the visitor came from (Leads > Revenue)
      msg.hidden = true; btn.disabled = true;
      fetch(f.getAttribute("action"), { method: "POST", headers: { "Content-Type": "application/json", "X-Requested-With": "fetch" }, body: JSON.stringify(data), credentials: "same-origin" })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok) throw { srv: res.j.error || res.j.message || "" };
          var box = doc.createElement("div"); box.className = "bl-enq-ok"; box.setAttribute("role", "status");
          var ck = doc.createElement("div"); ck.className = "ck"; ck.textContent = "\u2713";
          var h = doc.createElement("h3"); h.textContent = f.getAttribute("data-ok-title") || "Thank you!";
          var p = doc.createElement("p"); p.textContent = f.getAttribute("data-ok-text") || "";
          box.appendChild(ck); box.appendChild(h); box.appendChild(p); f.replaceWith(box);
        })
        .catch(function (e) { msg.textContent = (e && e.srv) || "We couldn't send your enquiry. Please try again."; msg.hidden = false; btn.disabled = false; });
    });
  });
})();
