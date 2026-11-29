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
