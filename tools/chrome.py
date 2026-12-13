#!/usr/bin/env python3
"""Shared header and footer for every page on the site.

Pages built by build_v3.py import header()/footer() from here.
Hand-made pages (About, the Classroom, the tools) get the same header and footer
written between marker comments by running:

    python3 tools/chrome.py

Safe to run again any time: it only replaces what sits between the markers.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Change these two when the domain moves (see REDESIGN notes in README).
SITE = "https://lawrencetotimeh.com"
EMAIL = "hello@lawrencetotimeh.com"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Public+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@500&display=swap">')
HEAD_LINKS = FONTS + '<link rel="stylesheet" href="/site.css"><script src="/site.js" defer></script>'

def icon(name, size=20):
    paths = {
        "people": '<circle cx="9" cy="7" r="4"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/><path d="M21 21v-2a4 4 0 0 0-3-3.85"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
        "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M16 13H8"/><path d="M16 17H8"/><path d="M10 9H8"/>',
        "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 5L2 7"/>',
        "map": '<path d="M1 6v16l7-4 8 4 7-4V2l-7 4-8-4-7 4z"/><path d="M8 2v16"/><path d="M16 6v16"/>',
        "play": '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4z"/>',
        "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
        "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
        "chev": '<path d="m6 9 6 6 6-6"/>',
        "menu": '<path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/>',
        "close": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
        "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    }
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>')

# The three tools, used by the header, the Tools page and the homepage.
TOOLS = [
    ("https://accountableusa.org/", "people", "Accountable", "See who represents you, from city council to Congress, and what they do.", "ps"),
    ("/class/stop/", "shield", "The Stop Kit", "What to do before, during and after a police stop.", "stop"),
    ("/playbook/", "book", "The Teen Playbook", "License, first job, taxes, turning 18. All 50 states + D.C.", "playbook"),
]

ACCOUNTABLE = "https://accountableusa.org/"
APP_STORE = "https://apps.apple.com/us/app/accountable-usa/id6833307790"
GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=app.accountable"

# The three lanes of the site: Accountable (follow), Watch (the receipts), Learn (the training).
WATCH = [
    ("https://watch.agentkodak.com/pg-county/", "file", "Maryland Watch: PG County", "Public records missions on where Prince George's County money went."),
    ("/class/", "map", "Jackson County, Mississippi", "Who holds the levers: every office in the Nolan Wells investigation."),
    ("/nolan/", "heart", "Justice for Nolan", "His parents are asking Congress to investigate. Sign the petition."),
]
LEARN = [
    ("/class/stop/", "shield", "The Stop Kit", "What to do before, during and after a police stop."),
    ("/playbook/", "book", "The Teen Playbook", "License, first job, taxes, turning 18. All 50 states + D.C."),
    ("/class/#teachers", "book", "For teachers", "Print-ready class guides. No devices needed."),
]

def _links(items):
    return "".join(f'<a class="ak-tool" href="{h}"><span class="ak-ic">{icon(i)}</span><span><b>{t}</b><span>{d}</span></span></a>' for h, i, t, d in items)

def _tool_links():
    return _links([(h, i, t, d) for h, i, t, d, _ in TOOLS])

def header(active=""):
    """active: one of watch, nolan, learn, stop, playbook, tools, about, book"""
    def cur(key):
        return ' aria-current="page"' if key == active else ""
    watch_on = ' aria-current="page"' if active in ("watch", "nolan") else ""
    learn_on = ' data-current' if active in ("learn", "stop", "playbook", "tools") else ""
    return f'''<!--ak:header--><div class="ak-chrome ak-head" id="ak-head"><a class="ak-skip" href="#main">Skip to content</a>
<div class="ak-bar"><a class="ak-logo" href="/" aria-label="Agent Kodak home"><img src="/img/logo/agent-kodak-nav.png" alt="Agent Kodak" width="158" height="80"></a>
<nav class="ak-nav" aria-label="Main"><a href="{ACCOUNTABLE}" data-goal="nav-accountable">Accountable</a><a href="/watch/"{watch_on}>Watch</a>
<div class="ak-dd"><button class="ak-ddbtn" type="button" aria-expanded="false" aria-controls="ak-tools"{learn_on}>Learn {icon("chev", 16)}</button>
<div class="ak-ddpanel" id="ak-tools">{_links(LEARN)}<a class="ak-ddall" href="/learn/">Everything in Learn &rarr;</a></div></div>
<a href="/about.html"{cur("about")}>About</a></nav>
<a class="ak-cta" href="/book/"{cur("book")}>Book Lawrence</a>
<button class="ak-menubtn" type="button" aria-expanded="false" aria-controls="ak-mobile" aria-label="Open menu"><span class="ak-i-open">{icon("menu", 22)}</span><span class="ak-i-close" style="display:none">{icon("close", 22)}</span></button></div>
<div class="ak-mobile" id="ak-mobile" hidden>{_links([(ACCOUNTABLE, "people", "Accountable", "Local politics, without the overwhelm. Free app.")])}
<h2>Watch</h2>{_links(WATCH)}
<h2>Learn</h2>{_links(LEARN)}
<h2>More</h2><a href="/about.html">About</a><a href="/press.html">Press kit</a><a href="/support.html">Support the work</a>
<a class="ak-cta" href="/book/">Book Lawrence</a></div></div><!--/ak:header-->'''

SOCIALS = [("YouTube", "https://www.youtube.com/@AgentKodak"), ("Instagram", "https://www.instagram.com/AgentKodak"),
           ("TikTok", "https://www.tiktok.com/@AgentKodak"), ("Facebook", "https://www.facebook.com/AgentKodak")]

def footer(sticky=False):
    watch = "".join(f'<li><a href="{h}">{t}</a></li>' for h, _, t, _ in WATCH)
    learn = "".join(f'<li><a href="{h}">{t}</a></li>' for h, _, t, _ in LEARN)
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in SOCIALS)
    st = f'<a class="ak-sticky ak-chrome" href="{ACCOUNTABLE}" data-goal="sticky-find">{icon("people")}Get Accountable, the free app</a>' if sticky else ""
    return f'''<!--ak:footer-->{st}<footer class="ak-chrome ak-foot"><div class="ak-fwrap"><div class="ak-fgrid">
<div class="ak-signup"><strong>Get the next update</strong><p>What we're watching and what you can do about it, by email about twice a month. Optional: everything here stays free without it.</p>
<form novalidate><label for="ak-em" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Email address</label><input id="ak-em" type="email" name="email" placeholder="you@example.com" autocomplete="email" required><button type="submit">Sign me up</button></form><p class="ak-note" aria-live="polite"></p></div>
<div><h2>Watch</h2><ul><li><a href="{ACCOUNTABLE}">Accountable app</a></li>{watch}<li><a href="/watch/">All of Watch</a></li></ul></div>
<div><h2>Learn</h2><ul>{learn}<li><a href="/learn/">All of Learn</a></li><li><a href="/book/">Book Lawrence</a></li><li><a href="/about.html">About</a></li><li><a href="/press.html">Press kit</a></li><li><a href="/support.html">Support the work</a></li></ul></div>
<div><h2>Follow @AgentKodak</h2><ul>{soc}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div></div>
<div class="ak-fbottom"><span>&copy; <span class="ak-year">2026</span> Lawrence Totimeh Jr. &middot; Agent Kodak &middot; The power of the people is greater than the people in power.</span><span>I'm an educator, not an attorney. Nothing here is legal advice. <a href="/privacy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a></span></div></div></footer><!--/ak:footer-->'''

# ---------- applying to hand-made pages ----------
HAND_PAGES = {  # path: (active key, sticky phone button)
    "about.html": ("about", False),
    "class/index.html": ("watch", False),
    "class/stop/index.html": ("stop", False),
    "playbook/index.html": ("playbook", False),
}

def apply(html, active="", sticky=False):
    # head links
    html = re.sub(r"<!--ak:head-->.*?<!--/ak:head-->", "", html, flags=re.S)
    html = html.replace("</head>", "<!--ak:head-->" + HEAD_LINKS + "<!--/ak:head--></head>", 1)
    # header right after <body ...>
    if "<!--ak:header-->" in html:
        html = re.sub(r"<!--ak:header-->.*?<!--/ak:header-->", lambda m: header(active), html, count=1, flags=re.S)
    else:
        html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + header(active), html, count=1)
    # footer right before </body>
    if "<!--ak:footer-->" in html:
        html = re.sub(r"<!--ak:footer-->.*?<!--/ak:footer-->", lambda m: footer(sticky), html, count=1, flags=re.S)
    else:
        i = html.rfind("</body>")
        html = html[:i] + footer(sticky) + "\n" + html[i:]
    return html

if __name__ == "__main__":
    for path, (active, sticky) in HAND_PAGES.items():
        full = os.path.join(ROOT, path)
        with open(full, encoding="utf-8") as f:
            html = f.read()
        new = apply(html, active, sticky)
        if new != html:
            with open(full, "w", encoding="utf-8") as f:
                f.write(new)
            print("updated", path)
        else:
            print("unchanged", path)
