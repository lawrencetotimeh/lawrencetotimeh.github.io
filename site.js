/* Shared behavior for the site header and footer (see tools/chrome.py).
   Settings for the whole site live in AK below. */
window.AK = window.AK || {
  email: "hello@lawrencetotimeh.com",
  // Free key from web3forms.com (sent to the email above). Empty = forms open the visitor's email app instead.
  web3forms: "",
  // Newsletter form address, e.g. "https://buttondown.com/api/emails/embed-subscribe/agentkodak".
  // Empty = signups arrive as an email to AK.email.
  newsletter: "",
  cashapp: "https://cash.app/$AgentKodak",
  // Your PayPal.me link, e.g. "https://www.paypal.com/paypalme/AgentKodak". Empty hides the PayPal button.
  paypal: ""
};

(function () {
  var AK = window.AK;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  // Skip link target
  var head = $("#ak-head");
  if (head && !document.getElementById("main")) {
    var n = head.nextElementSibling;
    while (n && (n.tagName === "SCRIPT" || n.tagName === "STYLE")) n = n.nextElementSibling;
    if (n) { n.id = n.id || "main"; if (n.id !== "main") { var s = $(".ak-skip"); if (s) s.setAttribute("href", "#" + n.id); } }
  }

  // Tools dropdown
  $$(".ak-dd").forEach(function (dd) {
    var btn = $(".ak-ddbtn", dd);
    function set(open) { dd.classList.toggle("open", open); btn.setAttribute("aria-expanded", open ? "true" : "false"); }
    btn.addEventListener("click", function (e) { e.stopPropagation(); set(!dd.classList.contains("open")); });
    dd.addEventListener("keydown", function (e) { if (e.key === "Escape") { set(false); btn.focus(); } });
    document.addEventListener("click", function (e) { if (!dd.contains(e.target)) set(false); });
    dd.addEventListener("focusout", function (e) { if (!dd.contains(e.relatedTarget)) set(false); });
  });

  // Phone menu
  var mb = $(".ak-menubtn"), mm = $("#ak-mobile");
  if (mb && mm) {
    mb.addEventListener("click", function () {
      var open = mm.hasAttribute("hidden");
      if (open) mm.removeAttribute("hidden"); else mm.setAttribute("hidden", "");
      mb.setAttribute("aria-expanded", open ? "true" : "false");
      mb.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      $(".ak-i-open", mb).style.display = open ? "none" : "";
      $(".ak-i-close", mb).style.display = open ? "" : "none";
    });
    $$("a", mm).forEach(function (a) { a.addEventListener("click", function () { if (a.hash && a.pathname === location.pathname) mb.click(); }); });
  }

  // Sticky phone button: hide when the footer is on screen
  var st = $(".ak-sticky"), ft = $(".ak-foot");
  if (st) {
    document.body.classList.add("ak-has-sticky");
    var footOn = false;
    function upd() { st.classList.toggle("ak-away", footOn || window.scrollY < 560); }
    if (ft && "IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { footOn = es[0].isIntersecting; upd(); }).observe(ft);
    }
    window.addEventListener("scroll", upd, { passive: true });
    upd();
  }

  // Show more: <div data-ak-more="3" data-ak-more-label="lessons"> shows the first 3 children, then a button.
  $$("[data-ak-more]").forEach(function (box) {
    var n = parseInt(box.getAttribute("data-ak-more"), 10) || 3, kids = Array.prototype.slice.call(box.children);
    if (kids.length <= n + 1) return;
    var extra = kids.slice(n);
    extra.forEach(function (k) { k.classList.add("ak-more-off"); });
    var wrap = document.createElement("div"); wrap.className = "ak-more";
    var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost";
    b.textContent = "Show all " + kids.length + " " + (box.getAttribute("data-ak-more-label") || "") + " (" + extra.length + " more)";
    b.addEventListener("click", function () {
      extra.forEach(function (k) { k.classList.remove("ak-more-off"); });
      wrap.remove();
      var f = extra[0].querySelector("a,button,iframe,[tabindex]"); if (f) f.focus({ preventScroll: true });
    });
    wrap.appendChild(b); box.parentNode.insertBefore(wrap, box.nextSibling);
    if (location.hash) { var el = document.getElementById(location.hash.slice(1)); if (el && extra.some(function (k) { return k.contains(el); })) b.click(); }
  });

  // Page tabs: <div data-ak-tabs data-label="..."> with child <div class="ak-tp" id=".." data-tab="Name">.
  // Without JavaScript every panel shows, stacked.
  $$("[data-ak-tabs]").forEach(function (box) {
    var panels = $$(".ak-tp", box).filter(function (p) { return p.parentNode === box; });
    if (panels.length < 2) return;
    var head = $("#ak-head");
    var bar = document.createElement("div"); bar.className = "ak-tabbar";
    var list = document.createElement("div"); list.className = "ak-tablist";
    list.setAttribute("role", "tablist"); list.setAttribute("aria-label", box.getAttribute("data-label") || "Page sections");
    bar.appendChild(list); box.insertBefore(bar, panels[0]);
    function headH() { return head ? head.offsetHeight : 0; }
    function setTop() { bar.style.top = headH() + "px"; }
    setTop(); window.addEventListener("resize", setTop);
    var tabs = panels.map(function (p, i) {
      var b = document.createElement("button");
      b.type = "button"; b.id = "tb-" + p.id; b.textContent = p.getAttribute("data-tab");
      b.setAttribute("role", "tab"); b.setAttribute("aria-controls", p.id);
      p.setAttribute("role", "tabpanel"); p.setAttribute("aria-labelledby", b.id);
      b.addEventListener("click", function () { show(i, false, true); });
      list.appendChild(b);
      if (i < panels.length - 1) {
        var nx = document.createElement("div"); nx.className = "ak-tpnext";
        var nb = document.createElement("button"); nb.type = "button";
        nb.textContent = "Next: " + panels[i + 1].getAttribute("data-tab") + " →";
        nb.addEventListener("click", function () { show(i + 1, true, true); });
        nx.appendChild(nb); p.appendChild(nx);
      }
      return b;
    });
    function toTop() { window.scrollTo(0, box.getBoundingClientRect().top + window.pageYOffset - headH()); }
    function show(i, focus, user) {
      tabs.forEach(function (t, j) { var on = i === j; t.setAttribute("aria-selected", on ? "true" : "false"); t.tabIndex = on ? 0 : -1; panels[j].hidden = !on; });
      if (focus) tabs[i].focus();
      if (user) { if (history.replaceState) history.replaceState(null, "", "#" + panels[i].id); toTop(); }
    }
    list.addEventListener("keydown", function (e) {
      var i = tabs.indexOf(document.activeElement), n = tabs.length, k = -1;
      if (i < 0) return;
      if (e.key === "ArrowRight") k = (i + 1) % n; else if (e.key === "ArrowLeft") k = (i - 1 + n) % n;
      else if (e.key === "Home") k = 0; else if (e.key === "End") k = n - 1;
      if (k > -1) { e.preventDefault(); show(k, true, true); }
    });
    function fromHash(scroll) {
      var id = decodeURIComponent(location.hash.slice(1)); if (!id) return false;
      var el = document.getElementById(id); if (!el) return false;
      for (var i = 0; i < panels.length; i++) if (panels[i] === el || panels[i].contains(el)) {
        show(i);
        if (scroll) { if (el === panels[i]) toTop(); else el.scrollIntoView(); }
        return true;
      }
      return false;
    }
    if (!fromHash(true)) show(0);
    window.addEventListener("hashchange", function () { fromHash(true); });
    box.classList.add("ak-tabs-on");
    window.addEventListener("beforeprint", function () { panels.forEach(function (p) { p.hidden = false; }); });
    window.addEventListener("afterprint", function () { if (!fromHash(false)) show(0); });
  });

  // Year
  $$(".ak-year").forEach(function (y) { y.textContent = new Date().getFullYear(); });

  // Payment links
  $$("[data-ak-pay]").forEach(function (a) {
    var url = AK[a.getAttribute("data-ak-pay")];
    if (url) a.href = url; else a.remove();
  });
  $$("[data-ak-email]").forEach(function (a) { a.href = "mailto:" + AK.email; if (!a.textContent.trim()) a.textContent = AK.email; });

  // Newsletter signup
  $$(".ak-signup form").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var input = $("input[type=email]", f), em = input.value.trim(), note = $(".ak-note", f.parentNode);
      if (!em || !input.checkValidity()) { input.focus(); return; }
      function ok() { note.innerHTML = '<span class="ak-ok">You’re in. Watch your inbox for the next lesson.</span>'; f.reset(); }
      if (AK.newsletter) {
        var d = new FormData(); d.append("email", em);
        fetch(AK.newsletter, { method: "POST", body: d, mode: "no-cors" }).then(ok, ok);
        if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "signup", title: "Newsletter signup", event: true });
      } else {
        location.href = "mailto:" + AK.email + "?subject=" + encodeURIComponent("Add me to the lesson emails") + "&body=" + encodeURIComponent("Please add " + em + " to the Agent Kodak lesson emails.");
        note.textContent = "Your email app should open. Press Send to finish.";
      }
    });
  });

  // Count clicks on any element with data-goal="name"
  document.addEventListener("click", function (e) {
    var g = e.target.closest && e.target.closest("[data-goal]");
    if (g && window.goatcounter && goatcounter.count) goatcounter.count({ path: g.getAttribute("data-goal"), title: g.textContent.trim().slice(0, 60), event: true });
  });
})();
