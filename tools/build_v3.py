#!/usr/bin/env python3
"""Generate the v3 pages for lawrencetotimeh.com from shared parts."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chrome import header, footer, icon, TOOLS, HEAD_LINKS, SITE, EMAIL

ICONS = '<link rel="icon" href="/favicon.ico"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'

def head(title, desc, canon, og="img/hero/image.jpg", ogtitle=None, ogdesc=None):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{canon}">
<meta property="og:title" content="{ogtitle or title}"><meta property="og:description" content="{ogdesc or desc}"><meta property="og:image" content="{SITE}/{og}"><meta property="og:url" content="{SITE}/{canon}"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0A0A0B">
{ICONS}
<!--ak:head-->{HEAD_LINKS}<!--/ak:head-->
<link rel="stylesheet" href="/v3.css">
<script data-goatcounter="https://agentkodak.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</head><body>'''

def nav(active=""):
    return header(active)

REVEAL = '''<script>
(function(){if(!('IntersectionObserver' in window)){document.querySelectorAll('.rev').forEach(function(e){e.classList.add('in')});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08});
document.querySelectorAll('.rev').forEach(function(el){io.observe(el)});
document.querySelectorAll('.yt').forEach(function(b){b.addEventListener('click',function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.getAttribute('data-id')+'?autoplay=1';f.title=b.getAttribute('aria-label');f.allow='accelerometer; autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;b.replaceWith(f)})});
})();
</script>'''

def FOOTER(sticky=False):
    return footer(sticky) + REVEAL + "\n</body></html>"

FOOT = FOOTER()
JOIN = ""

HOME_LD = '<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Person", "@id": "https://lawrencetotimeh.com/#person", "name": "Lawrence Totimeh Jr.", "alternateName": ["Lawrence Kwame Totimeh Jr.", "Lawrence Totimeh", "Agent Kodak", "AgentKodak"], "url": "https://lawrencetotimeh.com/", "image": "https://lawrencetotimeh.com/img/hero/image.jpg", "description": "Lawrence Totimeh Jr., known as Agent Kodak, is a U.S. Army combat veteran, program coordinator and civic educator. He teaches everyday people how power works, how to get answers in writing, and how to hold the people they elect accountable. He holds an M.S. from Virginia State University and is a TEDx speaker.", "jobTitle": ["Civic educator", "Program coordinator", "Social justice advocate", "Public speaker"], "birthPlace": {"@type": "Place", "name": "Newark, New Jersey"}, "homeLocation": {"@type": "Place", "name": "Washington, D.C. area"}, "alumniOf": {"@type": "CollegeOrUniversity", "name": "Virginia State University"}, "memberOf": {"@type": "Organization", "name": "Life Reign", "url": "https://lifereigndc.org/"}, "founder": {"@type": "Organization", "name": "Liberia Forward", "url": "https://www.liberiaforward.org/"}, "knowsAbout": ["Civic education", "Know your rights", "Public records", "Police accountability", "Social justice", "Government accountability"], "sameAs": ["https://www.youtube.com/@AgentKodak", "https://www.instagram.com/AgentKodak", "https://www.tiktok.com/@AgentKodak", "https://www.facebook.com/AgentKodak", "https://www.linkedin.com/in/sgttotimeh/", "https://www.liberiaforward.org/lawrence-totimeh", "https://www.youtube.com/watch?v=qIvFzfNngaw"]}, {"@type": "WebSite", "@id": "https://lawrencetotimeh.com/#website", "url": "https://lawrencetotimeh.com/", "name": "Lawrence Totimeh Jr. · Agent Kodak", "alternateName": "agentkodak.com", "publisher": {"@id": "https://lawrencetotimeh.com/#person"}, "inLanguage": "en"}]}</script>'
PRESS_LD = '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "ProfilePage", "url": "https://lawrencetotimeh.com/press.html", "mainEntity": {"@id": "https://lawrencetotimeh.com/#person"}}</script>'
WEB_LD = '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Service", "name": "One-page websites for small businesses", "provider": {"@id": "https://lawrencetotimeh.com/#person", "@type": "Person", "name": "Lawrence Totimeh Jr."}, "areaServed": "United States", "url": "https://lawrencetotimeh.com/websites.html", "offers": {"@type": "Offer", "price": "500", "priceCurrency": "USD", "description": "The Launch package: a one-page website"}}</script>'

def yt(id_, title):
    return (f'<div class="ytw"><button class="yt" type="button" data-id="{id_}" aria-label="Play video: {title}">'
            f'<img src="https://i.ytimg.com/vi/{id_}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
            f'<span class="pb"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="#fff"/></svg></span></button></div>')

# ---------------- HOME ----------------
LESSONS = [  # School of Law, in order (playlist PLS3fOn-lOHhs)
    ("oriWYFQN414", "Lesson 1", "No charges. No answers. Where we are"),
    ("DJh7g3wODFE", "Lesson 2", "No charges doesn't mean no court: the civil lawsuit"),
    ("YhJ-_J3wDDs", "Lesson 3", "What if they got new phones? Discovery"),
    ("DpazakdMzKM", "Lesson 4", "Why wasn't anybody charged? Probable cause"),
    ("-7KP9LSxC3Q", "Lesson 5", "New evidence and a new grand jury"),
    ("zKU3zLm7SJs", "Lesson 6 · Part 1", "The federal path: the three doors"),
    ("KnF-P05Y96k", "Lesson 6 · Part 2", "Where the feds at? Who knocked"),
    ("PRJ1wK_wpeA", "Lesson 6 · Part 3", "A “no” with no reason isn't allowed"),
    ("r8bkd_yQsOQ", "Lesson 7 · Part 1", "Who's connected to who in Mississippi?"),
]
PLAYLIST = "https://www.youtube.com/playlist?list=PLS3fOn-lOHhs"

def toolcards(feature_first=True, long=False):
    out = []
    for n, (h, i, t, d, key) in enumerate(TOOLS):
        feat = " feature" if (feature_first and n == 0) else ""
        go = {"ps": "Find yours", "stop": "Open the Stop Kit", "records": "Start a request", "playbook": "Pick your state"}[key]
        out.append(f'<a class="toolcard{feat}" href="{h}" data-goal="card-{key}"><span class="ic">{icon(i, 24)}</span><h3>{t}</h3><p>{TOOL_LONG[key] if long else d}</p><span class="go">{go} {icon("arrow", 18)}</span></a>')
    return "".join(out)

TOOL_LONG = {
    "ps": "Type your address once. See your U.S. representative, both senators, your governor and your state legislators, and in many places your mayor and local officials. Save them all to your phone in one tap. English and Spanish.",
    "stop": "Five rules for any police stop, what to say, and answers to the questions teens actually ask. Then write a Stop Report while it's fresh. Built for Mississippi, D.C., Maryland and Virginia.",
    "records": "Type your info once and get public records requests in your own words, ready to send from your own email. Learn what happens next and how long they have to answer.",
    "playbook": "Step-by-step sheets for a driver's license, a first job, a state ID, taxes, a bank account and turning 18. Pick your state, download the PDF, and hand it to your parent.",
}

def lesson_card(vid, label, title):
    return f'<div class="lesson">{yt(vid, label + ": " + title)}<div class="t"><small>{label}</small><b>{title}</b></div></div>'

SEEN = '''<div class="seen" aria-label="As seen in"><div class="wrap"><div class="logos"><span class="eyebrow">As seen in</span><span class="serif">Los Angeles Times</span><span class="serif">The New York Times</span><span class="sans">ESPN</span><span class="sans">TED<span style="color:#FF4450">x</span> speaker</span></div>
<div class="nums"><span><b>2.2M+</b>views</span><span><b>35K+</b>followers</span></div></div></div>'''

home = head("Agent Kodak · Free civic tools and lessons from Lawrence Totimeh Jr.",
            "Find your public servants, know your rights in a police stop, and get answers in writing. Free civic tools and lessons from Lawrence Totimeh Jr. (Agent Kodak), combat veteran and civic educator.", "",
            ogtitle="The power of the people is greater than the people in power.",
            ogdesc="Free civic tools: find your public servants, know your rights in a police stop, and get answers in writing.").replace("</head>", HOME_LD + "</head>") + nav("home") + f'''
<section class="hero dark"><div class="wrap">
<div>
<div class="eyebrow">Agent Kodak &middot; Free civic tools</div>
<h1>The power of the people is greater than <span class="red">the people in power.</span></h1>
<p class="sub">Find out who represents you, know your rights in a police stop, and get answers in writing. Free tools and lessons from a combat veteran and civic educator.</p>
<div class="cta"><a class="btn red" href="/publicservants/" data-goal="hero-find">{icon("people")} Find your public servants</a><a class="btn ghost" href="/tools/">See all free tools</a></div>
<p style="margin-top:22px;font-size:15px;color:var(--stone)">Booking a speaker? <a href="/book/" class="textlink">Book Lawrence {icon("arrow", 16)}</a></p>
</div>
<div class="photo"><img src="img/march/nolan-dc-2026-claire-megaphone.jpg" alt="Lawrence Totimeh Jr. with a megaphone raised, leading chants at the Justice for Nolan Wells march in Washington, D.C." width="801" height="1205" fetchpriority="high"><span class="tag">Photo: @c.l.a.i.r.e.s.a.v.a.r.y</span></div>
</div></section>
{SEEN}

<section class="lt" id="tools"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Free tools &middot; no sign-up</div><h2 style="margin-top:10px">Pick what you need</h2></div><a class="textlink" href="/tools/">All tools {icon("arrow", 18)}</a></div>
<div class="toolgrid rev">{toolcards()}</div>
</div></section>

<section class="light"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">The accountability cycle</div><h2 style="margin-top:10px">Democracy is a project, and you are the manager.</h2></div><a class="btn red" href="/publicservants/">Start step 1</a></div>
<ol class="steps rev">
<li class="step"><div class="n">01</div><h3>Know them</h3><p>Type your address. Save every public servant to your phone.</p></li>
<li class="step"><div class="n">02</div><h3>Write down the promise</h3><p>Screenshot what they said they'd do. That's your baseline.</p></li>
<li class="step"><div class="n">03</div><h3>Check in</h3><p>Go to their town hall every month or every three months and ask: "You said this. Where are we?"</p></li>
<li class="step"><div class="n">04</div><h3>Decide</h3><p>If they deliver, rehire them. If they don't, replace them.</p></li>
</ol>
</div></section>

<section class="dark" id="nolan"><div class="wrap split">
<div class="rev"><div class="eyebrow red">Featured case</div><h2 style="margin-top:12px">Justice for Nolan</h2>
<p class="lede muted" style="margin-top:20px">One young man's death. One family still waiting for answers. Lesson by lesson, we use the public record to show how a death investigation works, where it breaks down, and how to ask for answers in writing.</p>
<div class="cta" style="margin-top:30px"><a class="btn red" href="/nolan/">Go to the case hub</a><a class="btn ghost" href="/class/ontherecord/">Send the letter</a></div>
<p class="note" style="margin-top:20px">Lawrence is an educator, not an attorney. These lessons are not legal advice.</p></div>
<div class="rev">{lesson_card(*LESSONS[0])}</div>
</div></section>

<section class="light"><div class="wrap split">
<a class="media r169 rev" href="/class/" style="border:1px solid var(--ltline)"><img src="img/classroom.jpg" alt="The Classroom: an interactive map of who holds the levers in Jackson County, Mississippi" loading="lazy" style="object-position:0 0"></a>
<div class="rev"><div class="eyebrow">The Classroom &middot; for students and teachers</div><h2 style="margin-top:12px">See who holds the levers</h2>
<p class="lede muted" style="margin-top:18px">Every office, every connection, every source. An interactive map of one Mississippi county, with lessons, a timeline, a quiz and free lesson kits for teachers.</p>
<div class="cta" style="margin-top:28px"><a class="btn red" href="/class/">Explore the map</a><a class="btn ghost" href="/class/#teachers">Teacher kits</a></div></div>
</div></section>

<section class="dark panelbg"><div class="wrap">
<div class="split rev" style="align-items:end;margin-bottom:44px"><h2>From Trayvon to George Floyd to Nolan Wells. <span style="color:#FF4450">The tools have grown.</span></h2>
<p class="muted">For more than a decade, Lawrence has documented on the street and taught in the classroom. In Los Angeles on May 29, 2020, his photo led the <a href="https://enewspaper.latimes.com/infinity/article_share.aspx?guid=488bfc92-522a-47c3-af19-0da51f0909b4" target="_blank" rel="noopener">Los Angeles Times investigation</a> into police tactics at the George Floyd protests.</p></div>
<div class="frames rev">
<figure><img src="img/action1/image.jpg" alt="Lawrence face to face with a police line at the 2020 protests in Los Angeles" loading="lazy"><figcaption><b>Los Angeles Times</b> &middot; lead photo, May 29, 2020</figcaption></figure>
<figure><img src="img/action2/image.jpg" alt="Lawrence marching with a raised fist, as posted by The New York Times" loading="lazy" style="object-position:50% 38%"><figcaption><b>The New York Times</b> &middot; 2020</figcaption></figure>
<figure><img src="img/action3/image.jpg" alt="Lawrence at a police line, as aired on ESPN's First Take" loading="lazy" style="object-position:50% 40%"><figcaption><b>ESPN First Take</b> &middot; 2020</figcaption></figure>
</div></div></section>

<section class="lt"><div class="wrap split wide-l">
<div class="rev"><div class="eyebrow">Speaking, workshops &amp; hosting</div><h2 style="margin-top:12px">Bring this to your room</h2>
<p class="lede muted" style="margin-top:18px">Four interactive talks for people who were never taught civics, for HBCUs, high schools, churches, veteran groups and community organizations. Lawrence also hosts festivals, conferences and panels across the DMV.</p>
<ul class="list"><li>Democracy Is a Project, and You Are the Manager</li><li>Documentation Beats Conversation</li><li>We Paid For That</li><li>A Case Study: Nolan Xavier Wells</li></ul>
<div class="cta" style="margin-top:30px"><a class="btn red" href="/book/">Book Lawrence</a><a class="btn ghost" href="/book/#hosting">Hosting &amp; events</a></div></div>
<div class="media r45 rev"><img src="img/about-hosting.jpg" alt="Lawrence on the mic at an outdoor event" loading="lazy" width="1400" height="1749" style="object-position:50% 25%"></div>
</div></section>
''' + FOOTER(sticky=True)

# ---------------- TOOLS HUB ----------------
tools_hub = head("Free civic tools · Agent Kodak", "Free tools for everyday people: find and save your public servants, know your rights in a police stop, send public records requests, and the Teen Playbook for all 50 states.", "tools/") + nav("tools") + f'''
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">Free tools &middot; no sign-up &middot; no email gate</div>
<h1>Tools for everyday people</h1>
<p class="lede">Built to be used on your phone, in the moment you need them. Every tool is free, with no sign-up.</p>
</div></section>
<section class="lt"><div class="wrap">
<div class="toolgrid">{toolcards(feature_first=False, long=True)}</div>
</div></section>
<section class="light"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Also free</div><h2 style="margin-top:10px">Learn it, then use it</h2></div></div>
<div class="toolgrid">
<a class="toolcard" href="/class/"><span class="ic">{icon("map", 24)}</span><h3>The Classroom map</h3><p>Who holds the levers in Jackson County, Mississippi: every office, every connection, every source.</p><span class="go">Explore the map {icon("arrow", 18)}</span></a>
<a class="toolcard" href="/nolan/#lessons"><span class="ic">{icon("play", 24)}</span><h3>School of Law lessons</h3><p>A death investigation explained from the public record, one short video at a time.</p><span class="go">Start with Lesson 1 {icon("arrow", 18)}</span></a>
<a class="toolcard" href="/class/#teachers"><span class="ic">{icon("book", 24)}</span><h3>Teacher kits</h3><p>Student guides for middle and high school, teacher guides with answer keys, and the Stop Kit packet. Printable, no devices needed.</p><span class="go">Get the kits {icon("arrow", 18)}</span></a>
<a class="toolcard" href="/class/ontherecord/"><span class="ic">{icon("mail", 24)}</span><h3>On the Record for Nolan</h3><p>One letter to your House member and both senators. Yes, no or silent.</p><span class="go">Send the letter {icon("arrow", 18)}</span></a>
</div></div></section>
''' + FOOT

# ---------------- BOOK ----------------
TALKS = [
    ("Democracy Is a Project, and You Are the Manager", "The accountability cycle in plain language. Know your public servants, write down what they promised, check in, and decide whether they keep the job. Audiences leave with every official saved in their phone.", "High schools, colleges, churches, community groups."),
    ("Documentation Beats Conversation", "How to get answers in writing: public records requests, written complaints and letters to officials. Real examples of agencies answering paper when they ignored phone calls.", "Community organizations, advocacy groups, students."),
    ("We Paid For That", "Our tax dollars built it, so why are we paying twice? Drug prices, stadiums, data centers and corporate deals, with the receipts, and what to ask the people who approved them.", "Colleges, civic and labor groups, conferences."),
    ("A Case Study: Nolan Xavier Wells", "How a death investigation works, step by step, and where it can break down. Built from public records. Questions, not accusations.", "Law and criminal justice classes, HBCUs, community forums."),
]
talks_html = "".join(f'<div class="talk"><h3>{t}</h3><p>{d}</p><p class="leave"><b>Best for:</b> {b}</p></div>' for t, d, b in TALKS)

book = head("Book Lawrence · Talks, workshops and hosting · Agent Kodak", "Book Lawrence Totimeh Jr. (Agent Kodak) for a civic education talk, workshop, classroom series, panel, or to host your event. Schools, HBCUs, churches, veteran groups and community organizations.", "book/", "img/events-panel.jpg") + nav("book") + f'''
<section class="dark pagehero two-col"><div class="wrap">
<div><div class="eyebrow">Book Lawrence</div>
<h1>Bring this to your room</h1>
<p class="lede">Civic education talks and workshops for people who were never taught civics, and a host who runs the room. Tell me about your group and your date, and I'll reply within two business days.</p>
<div class="cta"><a class="btn red" href="#request" data-goal="book-top">Request a date</a><a class="btn ghost" href="/speaker-sheet.pdf">Speaker sheet (PDF)</a></div></div>
<div class="photo" style="height:auto;aspect-ratio:4/5"><img src="/img/march/nolan-dc-2026-claire-portrait.jpg" alt="Lawrence Totimeh Jr. holding a megaphone at the Justice for Nolan Wells march in Washington, D.C." width="900" height="1353" style="object-position:50% 0"><span class="tag">Photo: Claire Savary</span></div>
</div></section>

<section class="light" id="talks" style="padding-bottom:72px"><div class="wrap">
<nav class="tabs" aria-label="Booking options"><a class="on" href="#talks">Talks &amp; workshops</a><a href="#hosting">Hosting &amp; events</a><a href="#request">Request a date</a></nav>
<div class="sec-head" style="margin-top:44px"><div><div class="eyebrow">Four talks</div><h2 style="margin-top:10px">Interactive, and adaptable for teens or adults</h2></div></div>
<div class="talks">{talks_html}</div>
<div class="cards3" style="margin-top:20px">
<div class="pkg"><h3>Who it's for</h3><ul class="list" style="margin-top:14px"><li>HBCUs and colleges</li><li>High schools and middle schools</li><li>Churches</li><li>Veteran groups</li><li>Community organizations</li></ul></div>
<div class="pkg"><h3>How it runs</h3><ul class="list" style="margin-top:14px"><li>Keynote, 45 to 60 minutes</li><li>Workshop, 90 minutes to half a day</li><li>Classroom series, multiple sessions</li><li>Virtual or in person</li></ul></div>
<div class="pkg"><h3>Where he's spoken</h3><ul class="list" style="margin-top:14px"><li>TEDxSinkor, Monrovia</li><li>Smithsonian NMAAHC</li><li>Virginia State University</li><li>Marymount University</li><li>Alain LeRoy Locke High School, graduation 2020</li></ul></div>
</div>
</div></section>

<section class="dark" id="hosting"><div class="wrap">
<div class="split" style="align-items:start">
<div><div class="eyebrow">Hosting &amp; events</div><h2 style="margin-top:10px">The host who runs the room</h2>
<p class="lede muted" style="margin-top:18px">The DJ runs the music. He runs the room: grand entrances, toasts, transitions, timelines and the energy in between. Festivals, conferences, panels, weddings, banquets and community events across the DMV, solo or with DMV City Slickerz.</p></div>
<div class="stages" style="margin-top:0"><span>Smithsonian NMAAHC</span><span>George Mason University</span><span>Woolly Mammoth Theatre Co.</span><span>National Harbor</span><span>H Street Festival</span><span>DC Dept. of Human Services</span><span>Chocolate City Lit Fest</span><span>Virginia State University &middot; PG Alumni</span><span>Edith P. Wright Breast Cancer Foundation</span><span>Ivy Vine Charities</span><span>BARD DC</span><span>Love On The Lot</span><span>NE Summer Nights &middot; Langdon Park</span><span>Art All Night</span></div>
</div>
<div class="cards3" style="margin-top:44px">
<div class="pkg"><div class="eyebrow">The Host</div><ul class="list" style="margin-top:6px"><li>Private parties, banquets and community events</li><li>One prep call before the event</li><li>Up to 3 hours of coverage</li><li>He runs the mic, the timeline and the energy</li></ul></div>
<div class="pkg hot"><div class="tagline">Most booked</div><div class="eyebrow" style="margin-top:6px">The Wedding Host</div><ul class="list" style="margin-top:6px"><li>Planning call with the couple</li><li>Full run of show and timeline</li><li>Name pronunciations, grand entrance, toasts and transitions</li><li>Coordination with your DJ</li><li>Up to 5 hours of reception coverage</li></ul></div>
<div class="pkg"><div class="eyebrow">The Full Day</div><ul class="list" style="margin-top:6px"><li>Everything in The Wedding Host</li><li>Rehearsal attendance and ceremony support</li><li>Extended coverage into the after-party</li><li>Your day, carried start to finish</li></ul></div>
</div>
</div></section>

<section class="lt contact" id="request"><div class="wrap">
<div><div class="eyebrow">Request a date</div><h2 style="margin-top:10px">Tell me about your room</h2>
<p class="muted" style="margin-top:16px">Your organization, the date, the audience and what you want them to leave with. I reply within two business days.</p>
<p class="muted" style="margin-top:16px">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="muted" style="margin-top:16px"><b>Press?</b> Bios, photos and quick facts are in the <a href="/press.html">press kit</a>.</p></div>
<form class="form panel" id="bookForm" novalidate>
<div class="pair"><div><label for="name">Name</label><input id="name" autocomplete="name" required></div><div><label for="email">Email</label><input id="email" type="email" autocomplete="email" required></div></div>
<div class="pair"><div><label for="org">Organization</label><input id="org" autocomplete="organization"></div><div><label for="etype">What do you need?</label><select id="etype"><option>Talk or workshop</option><option>Classroom series</option><option>Event hosting</option><option>Wedding hosting</option><option>Panel</option><option>Press or interview</option><option>Something else</option></select></div></div>
<div class="pair"><div><label for="date">Date (or "flexible")</label><input id="date"></div><div><label for="size">Audience size</label><input id="size" inputmode="numeric"></div></div>
<div><label for="message">Anything else?</label><textarea id="message"></textarea></div>
<input type="checkbox" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><button class="btn red" type="submit" id="bookSend">Send request</button></div>
<p class="done" id="bookDone" hidden role="status"></p>
</form>
</div></section>
<script>
(function(){{
var f=document.getElementById('bookForm');if(!f)return;
document.querySelectorAll('.tabs a').forEach(function(a){{a.addEventListener('click',function(){{document.querySelectorAll('.tabs a').forEach(function(x){{x.classList.toggle('on',x===a)}})}})}});
function v(id){{var el=document.getElementById(id);return el?el.value.trim():''}}
f.addEventListener('submit',function(e){{e.preventDefault();
var nm=document.getElementById('name'),em=document.getElementById('email');
if(!v('name')){{nm.focus();return}} if(!em.value||!em.checkValidity()){{em.focus();return}}
var AK=window.AK||{{}},to=AK.email||'{EMAIL}',btn=document.getElementById('bookSend'),done=document.getElementById('bookDone');
var subject='Booking: '+v('etype')+' — '+v('name')+(v('org')?' ('+v('org')+')':'');
var body='Name: '+v('name')+'\\nEmail: '+v('email')+'\\nOrganization: '+v('org')+'\\nNeed: '+v('etype')+'\\nDate: '+v('date')+'\\nAudience size: '+v('size')+'\\n\\n'+v('message');
function ok(){{done.hidden=false;done.innerHTML='<b>Got it. Thank you!</b> I\\'ll reply to '+v('email')+' within two business days.';btn.disabled=true;btn.textContent='Sent';if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'booking-sent',title:'Booking sent',event:true}})}}
function mail(){{location.href='mailto:'+to+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);done.hidden=false;done.innerHTML='Your email app should open with everything filled in. Press <b>Send</b> there to finish. Nothing opened? Email '+to+'.'}}
if(!AK.web3forms){{mail();return}}
btn.disabled=true;btn.textContent='Sending...';
fetch('https://api.web3forms.com/submit',{{method:'POST',headers:{{'Content-Type':'application/json',Accept:'application/json'}},body:JSON.stringify({{access_key:AK.web3forms,subject:subject,from_name:'Agent Kodak website',replyto:v('email'),email:v('email'),botcheck:f.querySelector('.hp').checked,message:body}})}})
.then(function(r){{return r.json()}}).then(function(j){{if(j.success)ok();else throw 0}})
.catch(function(){{btn.disabled=false;btn.textContent='Send request';mail()}});
}});
}})();
</script>
''' + FOOT

# ---------------- SUPPORT ----------------
support = head("Support the work · Agent Kodak", "Every lesson and tool from Agent Kodak is free. If the work helped you or your community, you can back it directly.", "support.html") + nav("support") + f'''
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">Support the work</div>
<h1>Keep the lessons free</h1>
<p class="lede">The tools, the Classroom, the lessons and the templates are free, with no paywall and no email gate. If the work has been useful to you or your community, you can back it directly.</p>
<div class="cta"><a class="btn red" data-ak-pay="cashapp" href="https://cash.app/$AgentKodak" target="_blank" rel="noopener" data-goal="pay-cashapp">Cash App &middot; $AgentKodak</a><a class="btn ghost" data-ak-pay="paypal" href="#" target="_blank" rel="noopener" data-goal="pay-paypal">PayPal</a></div>
</div></section>
<section class="light"><div class="wrap two" style="align-items:start">
<div><div class="eyebrow">On a computer?</div><h2 style="margin-top:10px">Scan with your phone</h2>
<div class="qr"><div><a href="https://cash.app/$AgentKodak" target="_blank" rel="noopener"><img src="/img/qr-cashapp.png" alt="Cash App QR code for $AgentKodak"></a><span>Cash App</span></div></div></div>
<div><div class="eyebrow">Other ways to help</div><h2 style="margin-top:10px">Money isn't the only way</h2>
<ul class="list"><li>Share a tool with someone who needs it today</li><li><a href="/book/">Book a talk</a> for your school, church or organization</li><li>Like, comment and repost the lessons. It helps them reach more people</li><li>Sign up below to get each new lesson by email</li></ul></div>
</div></section>
''' + FOOT

def redirect_js(rules, default, canon):
    """Redirect page that can pick a target by #hash. rules: {hash: url}"""
    js = "var m={" + ",".join(f'"{k}":"{v}"' for k, v in rules.items()) + "};" + f'location.replace(m[location.hash]||"{default}")'
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={default}"><link rel="canonical" href="{SITE}/{canon}"><script>{js}</script></head><body><p>Moved. <a href="{default}">Continue</a></p></body></html>'


# ---------------- ACT ----------------
STATES = [("AL","Alabama"),("AK","Alaska"),("AZ","Arizona"),("AR","Arkansas"),("CA","California"),("CO","Colorado"),("CT","Connecticut"),("DE","Delaware"),("FL","Florida"),("GA","Georgia"),("HI","Hawaii"),("ID","Idaho"),("IL","Illinois"),("IN","Indiana"),("IA","Iowa"),("KS","Kansas"),("KY","Kentucky"),("LA","Louisiana"),("ME","Maine"),("MD","Maryland"),("MA","Massachusetts"),("MI","Michigan"),("MN","Minnesota"),("MS","Mississippi"),("MO","Missouri"),("MT","Montana"),("NE","Nebraska"),("NV","Nevada"),("NH","New Hampshire"),("NJ","New Jersey"),("NM","New Mexico"),("NY","New York"),("NC","North Carolina"),("ND","North Dakota"),("OH","Ohio"),("OK","Oklahoma"),("OR","Oregon"),("PA","Pennsylvania"),("RI","Rhode Island"),("SC","South Carolina"),("SD","South Dakota"),("TN","Tennessee"),("TX","Texas"),("UT","Utah"),("VT","Vermont"),("VA","Virginia"),("WA","Washington"),("WV","West Virginia"),("WI","Wisconsin"),("WY","Wyoming"),("DC","Washington, DC")]
STATE_OPTS = '<option value="">Choose your state</option>' + "".join(f'<option value="{c}">{n}</option>' for c, n in STATES)

LETTER = """Dear [Representative / Senator NAME],

I am a constituent in [CITY, STATE]. I am writing about the death of Nolan Xavier Wells, 18, found in the water off Horn Island, Mississippi, on July 6, 2026. Horn Island is managed by the National Park Service.

Federal officials reportedly told PEOPLE magazine that they assisted the state investigation and found no evidence of a crime. Both the state and the independent autopsies list the cause and manner of death as undetermined.

I am asking you to put three questions to the Justice Department and the National Park Service, and to send me the answers in writing:

1. The FBI reportedly told PEOPLE magazine that it assisted the state investigation and found no evidence of a crime. On October 7, 2026, the President told reporters, "We're looking at that. Yes, we are." Is any federal agency investigating Mr. Wells' death right now? If the FBI only assisted Jackson County, in what capacity, and on what dates?

2. Members of Congress wrote to the National Park Service asking its Investigative Services Branch to open a full investigation. Has the Park Service responded, and what did it say?

3. Both autopsies say cause and manner of death are undetermined. On what evidence did the Justice Department conclude there was nothing to investigate?

I am not asking anyone to be charged. I am asking for the questions to be answered on the record. If no federal agency will answer them, I ask that you request a hearing.

Please reply in writing to the address below.

Respectfully,
[YOUR NAME]
[STREET ADDRESS]
[CITY, STATE ZIP]
[EMAIL]"""

FOIA = """FOIA Request: jurisdictional status of Horn Island, Gulf Islands National Seashore

To the FOIA Officer, National Park Service:

Under the Freedom of Information Act, 5 U.S.C. 552, I request copies of records that state the legislative jurisdiction status (exclusive, concurrent, partial, or proprietary) of federal lands on Horn Island, Jackson County, Mississippi, within Gulf Islands National Seashore. This includes any jurisdiction maps, cession or acceptance documents, deeds with jurisdiction notes, and the park's entry in the Department of the Interior's inventory of legislative jurisdiction.

I also request any records from July 4, 2026 to the date of this request showing whether the National Park Service Investigative Services Branch opened, declined, or referred an investigation into the death of Nolan Xavier Wells, and any response to the 2026 congressional letter to the Acting Director on that subject.

I am a private citizen requesting these records for non-commercial, public education use. I ask that fees be waived; if fees would exceed $25, please contact me before processing. I prefer electronic copies.

Name: [YOUR NAME]
Mailing address: [ADDRESS]
Email: [EMAIL]
Date: [DATE]"""

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

nolan = head("Justice for Nolan · The case hub · Agent Kodak", "Everything on the death of Nolan Xavier Wells in one place: the School of Law lessons in order, the map of who holds the levers, the letter to Congress, and records requests. On the record.", "nolan/", "img/march/nolan-dc-2026.jpg", ogtitle="Justice for Nolan: the case hub") + nav("nolan") + f'''
<section class="dark pagehero two-col"><div class="wrap">
<div><div class="eyebrow red">Justice for Nolan &middot; Nolan Xavier Wells School of Law</div>
<h1>One case. Every tool. On the record.</h1>
<p class="lede">Nolan Xavier Wells, 18, was found in the water off Horn Island, Mississippi, on July 6, 2026. Both autopsies list the cause and manner of death as undetermined. Here is everything we've built to understand the case and to ask for answers in writing.</p>
<nav class="toc" aria-label="On this page"><a href="#lessons">The lessons</a><a href="#map">The map</a><a href="#act">Take action</a><a href="#letter">The letter</a><a href="#records">Records</a><a href="#doors">Every lawful door</a></nav></div>
<div class="photo" style="height:auto;aspect-ratio:4/3"><img src="/img/march/nolan-dc-2026.jpg" alt="Marchers at Freedom Plaza in Washington, D.C. carrying Justice for Nolan Wells signs" width="1078" height="802" style="object-position:50% 45%"><span class="tag">March for Nolan &middot; D.C. &middot; Nov. 1, 2026 &middot; Photo: @therealchancemeeting</span></div>
</div></section>

<section class="light" id="lessons"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">The School of Law</div><h2 style="margin-top:10px">Watch the lessons in order</h2><p class="muted" style="max-width:60ch">How a death investigation works, where it breaks down, and how to ask for answers in writing. Start with Lesson 1.</p></div><a class="btn ghost" href="{PLAYLIST}" target="_blank" rel="noopener">Full playlist on YouTube</a></div>
<div class="lessons rev">{"".join(lesson_card(*l) for l in LESSONS)}</div>
<p class="note rev" style="margin-top:24px">Lawrence is an educator, not an attorney. These lessons are not legal advice.</p>
</div></section>

<section class="dark panelbg" id="map"><div class="wrap split">
<a class="media r169 rev" href="/class/"><img src="/img/classroom.jpg" alt="Interactive map: who holds the levers in Jackson County, Mississippi" loading="lazy" style="object-position:0 0"></a>
<div class="rev"><div class="eyebrow">The map</div><h2 style="margin-top:10px">Who holds the levers in Jackson County</h2>
<p class="muted" style="margin-top:16px">Every office that touches a death investigation, from the island to the Governor, how each one connects back to you, and the timeline with its gaps marked.</p>
<div class="cta" style="margin-top:26px"><a class="btn red" href="/class/">Open the map</a><a class="btn ghost" href="/class/#timeline">Timeline + gaps</a></div></div>
</div></section>

<section class="lt" id="act"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Take action &middot; about ten minutes</div><h2 style="margin-top:10px">Ask the questions. On the record.</h2>
<p class="muted" style="max-width:62ch">Everything here goes to the offices that owe the public an answer. Nothing here targets a person.</p></div></div>
<div class="toolgrid rev">
<a class="toolcard feature" href="/class/ontherecord/" data-goal="nolan-ontherecord"><span class="ic">{icon("mail", 24)}</span><h3>Fastest: On the Record for Nolan</h3><p>Type your address once. We find your House member and both senators and fill in the letter for you. See who has answered on the public board.</p><span class="go">Send my letter {icon("arrow", 18)}</span></a>
<a class="toolcard" href="/publicservants/"><span class="ic">{icon("people", 24)}</span><h3>Find all your officials</h3><p>Federal, state and local. Save them to your phone so you can call and write any time.</p><span class="go">Find yours {icon("arrow", 18)}</span></a>
<a class="toolcard" href="/class/records/"><span class="ic">{icon("file", 24)}</span><h3>Records Mission</h3><p>Ready-to-send public records requests about the case, in your own words, from your own email.</p><span class="go">Start a request {icon("arrow", 18)}</span></a>
</div>
<p class="note rev" style="margin-top:22px">Prefer to call? The Capitol switchboard connects you to any office: <b>202-224-3121</b>. Say your name, your city, and that you are calling about the federal review of Nolan Xavier Wells' death. Then read the three questions below.</p>
</div></section>

<section class="dark" id="letter"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Or write it yourself</div><h2 style="margin-top:8px">Send the three questions</h2></div></div>
<p class="muted rev" style="max-width:62ch">Fill in your name and city, copy the letter, and paste it into each office's contact form. Three offices, same letter. Offices count letters. They answer the ones that ask specific questions.</p>
<form class="form rev act-form" onsubmit="return false">
<div class="pair"><div><label for="yname">Your name</label><input id="yname" placeholder="First Last"></div><div><label for="ycity">City, State</label><input id="ycity" placeholder="Pascagoula, MS"></div></div>
<div><label for="ltr">The letter</label><textarea id="ltr" class="tall">{esc(LETTER)}</textarea></div>
<div class="cta"><button class="btn red" type="button" id="copyLtr">Copy letter</button><button class="btn ghost" type="button" id="dlLtr">Download .txt</button></div>
<p class="muted" style="font-size:13px">Edit anything. Keep the three questions. Replace the bracketed parts before you send.</p>
</form>
</div></section>

<section class="light" id="records"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Request the record</div><h2 style="margin-top:8px">Ask the Park Service in writing</h2></div></div>
<p class="muted rev" style="max-width:62ch">Door one in Lesson 6 depends on one fact nobody has published: what kind of federal land Horn Island is. A records request to the National Park Service is how a citizen gets that answer. Any person can file one. It's free for most requests.</p>
<form class="form rev act-form" onsubmit="return false">
<div><label for="foia">The request</label><textarea id="foia" class="tall">{esc(FOIA)}</textarea></div>
<div class="cta"><button class="btn red" type="button" id="copyFoia">Copy request</button><a class="btn ghost" href="https://securefoia.doi.gov/" target="_blank" rel="noopener">File at Interior's FOIA portal</a><a class="btn ghost" href="https://www.foia.gov/" target="_blank" rel="noopener">Or FOIA.gov</a></div>
<p class="muted" style="font-size:13px">Pick "National Park Service" as the agency. Save your request number. The law gives them 20 working days to respond. Keep whatever they send you. That answer is your documentation.</p>
</form>
</div></section>

<section class="dark panelbg" id="doors" style="border-top:1px solid var(--line)"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Every lawful door</div><h2 style="margin-top:8px">Where else to take it</h2></div></div>
<div class="cards3 rev">
<div class="pkg"><div class="eyebrow">Oversight</div><h3 style="margin:10px 0 12px">Committees hold hearings</h3><p class="muted">The House and Senate Judiciary Committees oversee the Justice Department. The Natural Resources (House) and Energy and Natural Resources (Senate) Committees oversee the Park Service. Ask your member to request a hearing.</p><ul class="list" style="margin-top:14px"><li><a href="https://judiciary.house.gov/" target="_blank" rel="noopener">House Judiciary</a></li><li><a href="https://www.judiciary.senate.gov/" target="_blank" rel="noopener">Senate Judiciary</a></li></ul></div>
<div class="pkg"><div class="eyebrow">Civil rights</div><h3 style="margin:10px 0 12px">Report to the Civil Rights Division</h3><p class="muted">The Justice Department's Civil Rights Division takes reports from the public. A report is not a charge. It is a record that you asked, with a date on it.</p><ul class="list" style="margin-top:14px"><li><a href="https://civilrights.justice.gov/" target="_blank" rel="noopener">civilrights.justice.gov</a></li><li><a href="https://oig.justice.gov/hotline" target="_blank" rel="noopener">DOJ Inspector General hotline</a></li></ul></div>
<div class="pkg hot"><div class="tagline">November 3, 2026</div><div class="eyebrow" style="margin-top:6px">Vote</div><h3 style="margin:10px 0 12px">Whoever holds the gavels holds subpoena power</h3><p class="muted">The next Congress is seated January 3, 2027. Committee chairs decide who gets called to testify under oath. No party, no names here. Just the fact that your vote picks who holds the gavel.</p><ul class="list" style="margin-top:14px"><li><a href="https://vote.gov/" target="_blank" rel="noopener">Register or check your registration</a></li></ul></div>
</div>
<p class="muted rev" style="font-size:13px;margin-top:22px">Agent rules apply to every step: learn the law, document, vote, follow up, never harass. Our enemy is injustice, not people. I'm an educator, not an attorney. Nothing here is legal advice.</p>
</div></section>

<section class="light"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Then</div><h2 style="margin-top:8px">Name your gap</h2></div></div>
<p class="muted rev" style="max-width:62ch">When you get an answer, or no answer by the deadline, that's documentation. Keep it. Name the gap you found in the comments on the Lesson 6 video so other agents can see it. That's how the record gets built: one letter at a time.</p>
<div class="cta rev" style="margin-top:26px"><a class="btn red" href="/class/records/">Records Mission: send a request in 3 minutes</a><a class="btn ghost" href="#lessons">Back to the lessons</a><a class="btn ghost" href="/class/">The Classroom</a></div>
</div></section>
<script>
(function(){{
var base=document.getElementById('ltr').value;
function fill(){{var n=document.getElementById('yname').value.trim(),c=document.getElementById('ycity').value.trim();var t=base;if(n)t=t.split('[YOUR NAME]').join(n);if(c)t=t.split('[CITY, STATE]').join(c);document.getElementById('ltr').value=t}}
document.getElementById('yname').addEventListener('input',fill);document.getElementById('ycity').addEventListener('input',fill);
function copy(id,btn,label){{var el=document.getElementById(id);el.select();el.setSelectionRange(0,99999);var done=function(){{btn.textContent='Copied';setTimeout(function(){{btn.textContent=label}},1800)}};if(navigator.clipboard){{navigator.clipboard.writeText(el.value).then(done,function(){{document.execCommand('copy');done()}})}}else{{document.execCommand('copy');done()}}}}
var cb=document.getElementById('copyLtr');cb.addEventListener('click',function(){{copy('ltr',cb,'Copy letter')}});
var cf=document.getElementById('copyFoia');cf.addEventListener('click',function(){{copy('foia',cf,'Copy request')}});
document.getElementById('dlLtr').addEventListener('click',function(){{var b=new Blob([document.getElementById('ltr').value],{{type:'text/plain'}});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='letter-nolan-xavier-wells.txt';a.click()}});
}})();
</script>
''' + JOIN + FOOT

press = head("Press · Lawrence Totimeh Jr.", "Press kit for Lawrence Totimeh Jr. (Agent Kodak): short and long bios, a downloadable photo, quick facts and media contact.", "press.html").replace("</head>", PRESS_LD + "</head>") + nav("") + '''
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">Press · Media kit</div>
<h1>Press kit</h1>
<p class="lede">Bios, a photo and quick facts for stories, introductions and event programs. For interviews and requests, email <a href="mailto:hello@lawrencetotimeh.com?subject=Press%20request" style="color:var(--paper)">hello@lawrencetotimeh.com</a> with your outlet and deadline.</p>
</div></section>

<section class="light"><div class="wrap two">
<div class="rev">
<div class="eyebrow">Short bio · about 60 words</div>
<p class="lede" id="bio-short" style="margin-top:12px">Lawrence Totimeh Jr., known as Agent Kodak, is a U.S. Army combat veteran, program coordinator and civic educator. He teaches everyday people how power works, how to get answers in writing, and how to hold the people they elect accountable. He holds an M.S. from Virginia State University and is a TEDx speaker.</p>
<div class="cta" style="margin-top:16px"><button class="btn ghost copybio" type="button" data-t="bio-short" style="color:var(--ink);border-color:var(--ink)">Copy short bio</button></div>
<div class="eyebrow" style="margin-top:40px">Courte biographie · en français (traduction)</div>
<p id="bio-fr" lang="fr" style="margin-top:12px">Lawrence Totimeh Jr., connu sous le nom d'Agent Kodak, est un vétéran de combat de l'armée américaine, coordinateur de programmes et éducateur civique. Il apprend aux citoyens ordinaires comment fonctionne le pouvoir, comment obtenir des réponses par écrit et comment demander des comptes à leurs élus. Il est titulaire d'un master de Virginia State University et intervenant TEDx.</p>
<div class="cta" style="margin-top:16px"><button class="btn ghost copybio" type="button" data-t="bio-fr" style="color:var(--ink);border-color:var(--ink)">Copier la biographie</button></div>
</div>
<div class="photo rev"><img src="img/hero/image.jpg" alt="Lawrence Totimeh Jr. in a gray suit with a Liberian flag lapel pin" width="1206" height="1809" loading="lazy"><div class="tag">Official photo</div></div>
</div></section>

<section class="light lt"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Photo</div><h2 style="margin-top:8px">Photos</h2></div></div>
<p class="muted rev">Free to use with stories about Lawrence and his work. Credit the official photo: Courtesy of Lawrence Totimeh Jr.</p>
<div class="cta rev" style="margin-top:18px"><a class="btn red" href="img/hero/image.jpg" download="Lawrence-Totimeh-Jr.jpg">Download photo (JPG, 1206 x 1809)</a></div>
<div class="rev" style="margin-top:34px;max-width:420px"><img src="img/march/nolan-dc-2026-claire-portrait.jpg" alt="Portrait of Lawrence Totimeh Jr. holding a megaphone at the Justice for Nolan Wells march in Washington, D.C." width="900" height="1353" loading="lazy" style="width:100%;height:auto;display:block"></div>
<p class="muted" style="margin-top:10px;font-size:14px">Portrait at the Justice for Nolan Wells march, Washington, D.C., Nov. 1, 2026. Photo credit (required): Claire Savary, @c.l.a.i.r.e.s.a.v.a.r.y, clairesavary.com.</p>
<div class="cta" style="margin-top:12px"><a class="btn ghost" href="img/march/nolan-dc-2026-claire-portrait.jpg" download="Lawrence-Totimeh-Jr-portrait-Claire-Savary.jpg" style="color:var(--ink);border-color:var(--ink)">Download portrait (JPG, 900 x 1353)</a></div>
<div class="rev" style="margin-top:34px;max-width:760px"><img src="img/march/nolan-dc-2026.jpg" alt="Marchers in Washington, D.C. carrying Justice for Nolan Wells signs" width="1078" height="802" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--ltline)">
<p class="muted" style="margin-top:10px;font-size:14px">March for Nolan Xavier Wells ("One March. Fifty States."), Freedom Plaza, Washington, D.C., Nov. 1, 2026. Lead organizer: Tyler. Photo credit (required): @therealchancemeeting. Web size; for a full-size file, email hello@lawrencetotimeh.com.</p>
<div class="cta" style="margin-top:12px"><a class="btn ghost" href="img/march/nolan-dc-2026.jpg" download="Justice-for-Nolan-Wells-DC-march.jpg" style="color:var(--ink);border-color:var(--ink)">Download march photo (JPG, 1078 x 802)</a></div></div>
<div class="rev" style="margin-top:34px;max-width:760px"><img src="img/march/nolan-dc-2026-megaphone.jpg" alt="Lawrence leading chants on a megaphone at the Justice for Nolan Wells march in Washington, D.C." width="1058" height="801" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--ltline)">
<p class="muted" style="margin-top:10px;font-size:14px">Lawrence on the megaphone at the Justice for Nolan Wells march, Washington, D.C., Nov. 1, 2026. Photo credit (required): Bill Lee Photography, @billleephotography. Web size.</p>
<div class="cta" style="margin-top:12px"><a class="btn ghost" href="img/march/nolan-dc-2026-megaphone.jpg" download="Lawrence-Totimeh-megaphone-DC-march.jpg" style="color:var(--ink);border-color:var(--ink)">Download megaphone photo (JPG, 1058 x 801)</a></div></div>
<div class="rev" style="margin-top:34px">
<p class="muted" style="font-size:14px;max-width:760px">More from the Justice for Nolan Wells march, Washington, D.C., Nov. 1, 2026. Photo credit (required): @c.l.a.i.r.e.s.a.v.a.r.y on Instagram. Web size.</p>
<style>.claire3{display:grid;grid-template-columns:1fr 1.5fr 1fr;gap:16px;align-items:start;margin-top:14px}@media(max-width:760px){.claire3{grid-template-columns:1fr}}</style>
<div class="claire3"><figure style="margin:0"><img src="img/march/nolan-dc-2026-claire-megaphone.jpg" alt="Lawrence Totimeh Jr. with a megaphone raised at the Justice for Nolan Wells march" width="801" height="1205" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--ltline)"><figcaption class="cta" style="margin-top:10px"><a class="btn ghost" href="img/march/nolan-dc-2026-claire-megaphone.jpg" download="Lawrence-Totimeh-megaphone-color.jpg" style="color:var(--ink);border-color:var(--ink)">Download (801 x 1205)</a></figcaption></figure><figure style="margin:0"><img src="img/march/nolan-dc-2026-claire-crowd.jpg" alt="Lawrence Totimeh Jr. leading chants in the crowd at the Justice for Nolan Wells march" width="1206" height="800" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--ltline)"><figcaption class="cta" style="margin-top:10px"><a class="btn ghost" href="img/march/nolan-dc-2026-claire-crowd.jpg" download="Lawrence-Totimeh-march-crowd.jpg" style="color:var(--ink);border-color:var(--ink)">Download (1206 x 800)</a></figcaption></figure><figure style="margin:0"><img src="img/march/nolan-dc-2026-claire-kohen.jpg" alt="Lawrence Totimeh Jr. on the megaphone with Justice for Nolan Wells and Justice for Kohen Wiley signs behind him" width="801" height="1205" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--ltline)"><figcaption class="cta" style="margin-top:10px"><a class="btn ghost" href="img/march/nolan-dc-2026-claire-kohen.jpg" download="Lawrence-Totimeh-march-signs.jpg" style="color:var(--ink);border-color:var(--ink)">Download (801 x 1205)</a></figcaption></figure></div></div>
</div></section>

<section class="dark" id="logo"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Logo</div><h2 style="margin-top:8px">The Agent Kodak logo</h2></div></div>
<p class="muted rev" style="max-width:62ch">Use the white logo on dark backgrounds and the black logo on light ones. Use the all-white version on busy photos. Please don't stretch it, recolor it or add effects.</p>
<div class="rev" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:26px">
<figure style="margin:0;background:#0A0A0B;border:1px solid var(--line);padding:26px"><img src="img/logo/agent-kodak-logo-white.png" alt="Agent Kodak logo, white" loading="lazy" style="width:100%;height:auto"><figcaption class="muted" style="font-size:13px;margin-top:12px"><a href="img/logo/agent-kodak-logo-white.png" download style="color:var(--paper)">White, for dark backgrounds (PNG)</a></figcaption></figure>
<figure style="margin:0;background:#F2EFE9;padding:26px"><img src="img/logo/agent-kodak-logo-black.png" alt="Agent Kodak logo, black" loading="lazy" style="width:100%;height:auto"><figcaption style="font-size:13px;margin-top:12px"><a href="img/logo/agent-kodak-logo-black.png" download style="color:#0A0A0B">Black, for light backgrounds (PNG)</a></figcaption></figure>
<figure style="margin:0;background:#5a5a5e;padding:26px"><img src="img/logo/agent-kodak-logo-allwhite.png" alt="Agent Kodak logo, all white" loading="lazy" style="width:100%;height:auto"><figcaption style="font-size:13px;margin-top:12px"><a href="img/logo/agent-kodak-logo-allwhite.png" download style="color:#fff">All white, for photos and one-color print (PNG)</a></figcaption></figure>
<figure style="margin:0;background:#0A0A0B;border:1px solid var(--line);padding:26px;text-align:center"><img src="img/logo/ak-mark-white.png" alt="AK mark" loading="lazy" style="height:150px;width:auto"><figcaption class="muted" style="font-size:13px;margin-top:12px"><a href="img/logo/ak-mark-white.png" download style="color:var(--paper)">AK mark, white</a> · <a href="img/logo/ak-mark-black.png" download style="color:var(--paper)">black</a> · <a href="img/logo/ak-profile-dark-1080.png" download style="color:var(--paper)">square profile picture</a></figcaption></figure>
</div>
</div></section>

<section class="light"><div class="wrap">
<div class="eyebrow rev">Long bio · about 150 words</div>
<div id="bio-long" class="rev" style="max-width:70ch;margin-top:12px">
<p>Lawrence Totimeh Jr., known online as Agent Kodak, is a Liberian American civic educator, social justice advocate and U.S. Army combat veteran who served in Iraq. After more than ten years as an educator, he now teaches civics to the people school skipped: how government actually works, who holds power, and how ordinary people can hold it accountable.</p>
<p style="margin-top:14px">His lessons turn public records into plain, visual explainers. His campaign On the Record for Nolan asks every member of Congress one question in writing about the death of Nolan Xavier Wells: yes, no or silent. His free Know Your Public Servants tool lets anyone type in their address and save their elected officials to their phone.</p>
<p style="margin-top:14px">Lawrence holds an M.S. from Virginia State University and has spoken at TEDxSinkor. He is based in the Washington, D.C. area. His message is simple: the power of the people is greater than the people in power.</p>
</div>
<div class="cta rev" style="margin-top:16px"><button class="btn ghost copybio" type="button" data-t="bio-long" style="color:var(--ink);border-color:var(--ink)">Copy long bio</button></div>
</div></section>

<section class="dark"><div class="wrap two">
<div class="rev"><div class="eyebrow">Quick facts</div>
<ul class="list" style="margin-top:16px">
<li><b>Name:</b> Lawrence Totimeh Jr. (Agent Kodak on social media)</li>
<li><b>Based:</b> Washington, D.C. area</li>
<li><b>Work:</b> Civic educator, program coordinator, social justice advocate, speaker</li>
<li><b>Service:</b> U.S. Army, Baghdad, Iraq, 2011 (Operation New Dawn)</li>
<li><b>Education:</b> Virginia State University: B.S., graduate certificate, M.S.</li>
<li><b>Reach:</b> Over 2.2 million views in 2026: 1M+ on Facebook, 960K+ on Instagram, 219K+ on TikTok. 35,000+ followers across Facebook, Instagram, TikTok and YouTube.</li>
<li><b>Social:</b> @AgentKodak on YouTube, Instagram, TikTok and Facebook</li>
<li><b>Note:</b> He is an educator, not an attorney.</li>
</ul></div>
<div class="rev"><div class="eyebrow">As seen in</div>
<ul class="list" style="margin-top:16px">
<li><a href="https://enewspaper.latimes.com/infinity/article_share.aspx?guid=488bfc92-522a-47c3-af19-0da51f0909b4" target="_blank" rel="noopener">Los Angeles Times</a>, 2020: his photo led an investigation into police tactics at the George Floyd protests</li>
<li>The New York Times, 2020: images of him marching</li>
<li>ESPN First Take, 2020: protest footage</li>
<li><a href="https://www.youtube.com/watch?v=qIvFzfNngaw" target="_blank" rel="noopener">TEDxSinkor</a>, Monrovia, Liberia</li>
</ul>
<div class="cta" style="margin-top:26px"><a class="btn red" href="speaker-sheet.pdf">Speaker sheet (PDF)</a><a class="btn ghost" href="about.html">Full story</a></div>
</div>
</div></section>
<script>document.querySelectorAll('.copybio').forEach(function(b){var l=b.textContent;b.addEventListener('click',function(){var t=document.getElementById(b.getAttribute('data-t')).innerText.trim();var done=function(){b.textContent='Copied';setTimeout(function(){b.textContent=l},1800)};if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){prompt('Copy',t)})}else{prompt('Copy',t)}})});</script>
''' + JOIN + FOOT

# ---------------- Websites (services + 10-question form) ----------------
WEB3FORMS_KEY = ""  # paste the free Web3Forms access key here; until then the form falls back to email
WQ = [
 ("q1", "Who are you?", "Your name or business name, what you do, and where you do it.",
  ["Braids by Destiny. Knotless braids and locs. Southeast D.C.", "Green Edge Lawn Care. Mowing and yard cleanup in Prince George's County.", "Bright Path Tutoring. Math and reading help for grades 3 to 8, online and in Richmond."],
  "Fill in the blank: “I help (who) with (what) in (where).”"),
 ("q2", "What should people know first?", "If someone reads only one sentence about you, what should it say? Then add 2 or 3 sentences on who you help and how their life is better after.",
  ["Braids that last, done neat and on time. Most clients leave in under 5 hours and their style lasts 6 to 8 weeks.", "A clean yard without the weekend work. We show up on the same day every week, so you never have to think about it.", "Your child can catch up and feel confident again. I work one on one, and parents get a short update after every session."],
  "Think about what customers say when they thank you. That's usually your best first sentence."),
 ("q3", "What should visitors do next?", "How should people reach you or buy from you? Call, text, email, book online, or something else? If you book online, paste the link.",
  ["Book on my Square page: square.site/book/...", "Call or text for a free quote.", "Email me to set up a free 15-minute call."],
  "Pick the one way you most want people to contact you. One clear choice works better than five."),
 ("q4", "Photo and colors", "What photo do you want at the top: you, your logo, your work or your space? Tell me colors you like or don't. You'll send the photo when I reply by email.",
  ["A clear photo of me smiling, in good light.", "My logo, plus a before-and-after of my best work.", "I like black and gold. No pink, please."],
  "Stand facing a window during the day and have a friend take a photo with your phone. Not sure about colors? I'll show you 5 options."),
 ("q5", "Anything to announce right now?", "A sale, grand opening, event, new service or “now booking” note to show near the top. Include the date and a link. If not, just say “no.”",
  ["Holiday special: 15% off all braids booked by Dec. 15.", "Now booking spring cleanups. Spots fill by March 1.", "Free reading check for new students in January."],
  "Say “no.” This box is optional, and you can add one later."),
 ("q6", "What do you offer?", "Your main services or products, 2 to 6 of them, with one sentence each. Add prices if you want them shown. “Starting at” prices work well.",
  ["Knotless braids: small, medium or large, any length. Starting at $180.", "Weekly mowing: mow, edge and blow. Starting at $45 a visit.", "One-on-one tutoring: 1 hour, online or in person. $50 a session, or 4 for $180."],
  "Write down what people ask you for most. Those are your services. If prices change a lot, leave them off and say “Call for a quote.”"),
 ("q7", "What's your story?", "How did you get started, and why do you do this? A few sentences is plenty. Personal is good. People buy from people.",
  ["I started braiding my little sisters' hair at 12. By high school, half my block was in my chair. I opened my own space in 2023.", "I worked for a big landscaping company for 6 years. I started Green Edge to give customers the care I always wanted to give them.", "I taught 4th grade for 8 years. I saw how fast kids grow with one-on-one time, so I started tutoring full time."],
  "Answer these: When did you start? What made you start? What do you love about it?"),
 ("q8", "Why should people trust you?", "2 or 3 quick facts. Numbers work best.",
  ["5 years braiding. 1,000+ clients. Licensed in D.C.", "Licensed and insured. 200+ yards a week. Family owned.", "8 years as a certified teacher. 90% of my students raised their grades."],
  "Count anything: years doing this, customers served, 5-star reviews, licenses, awards. New business? Count your years of experience, not the business's age."),
 ("q9", "What do customers say?", "2 or 3 short quotes from real customers, with their first name and last initial. Only quotes they said you can share.",
  ["“My braids lasted 8 weeks and still looked fresh.” Tasha M.", "“They never miss a week. My yard has never looked better.” Robert J.", "“My son went from a D to a B in math in one semester.” Angela W."],
  "Copy nice texts, Google reviews or Instagram comments. Or text 3 happy customers: “Can I put a short quote from you on my new website?” No quotes yet? Leave it blank."),
 ("q10", "How do people reach you?", "Everything you want on the site: phone (only if you want it public), hours, city or area you serve, and social links. Do you already own a web address?",
  ["Text 202-555-0100 · Tue to Sat, 9am to 6pm · Southeast D.C. · Instagram @braidsbydestiny · No web address yet."],
  "No business email or web address yet? That's normal. I'll help you get both. A web address costs about $15 a year and should be in your name."),
]
def _wq(i, q):
    k, title, ask, ex, tip = q
    exs = "".join(f"<li>{x}</li>" for x in ex)
    req = " required" if k in ("q1", "q2", "q6") else ""
    return f'''<div class="wq rev"><label for="{k}"><span class="wn">{i:02d}</span>{title}</label>
<p class="wask">{ask}</p>
<details class="wex"><summary>See examples</summary><ul>{exs}</ul><p><b>Stuck?</b> {tip}</p></details>
<textarea id="{k}" name="{k}" data-q="{i}. {title}"{req}></textarea></div>'''

websites = head("Websites for small businesses · Lawrence Totimeh Jr.", "A clean one-page website for your business. Answer 10 questions, get a free mockup, and pay only if you want to move forward. $500, built by Lawrence Totimeh Jr.", "websites.html").replace("</head>", WEB_LD + "</head>") + nav("") + '''
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">Website services · for new and small businesses</div>
<h1>Get a website<br>that works.</h1>
<p class="lede">One clean page that looks good on phones, shows what you do, and makes it easy for customers to reach you. Answer 10 questions below. I send you a free mockup. You only pay if you want to move forward.</p>
<div class="cta" style="margin-top:30px"><a class="btn red" href="#start">Start the 10 questions</a><a class="btn ghost" href="#how">How it works</a></div>
</div></section>

<section class="light" id="how"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">How it works</div><h2 style="margin-top:8px">Three steps. No tech skills needed.</h2></div></div>
<div class="wsteps rev">
<div class="card"><div class="v">1</div><div class="l"><b>Answer 10 questions.</b> Short answers are fine. Every question has examples if you get stuck.</div></div>
<div class="card"><div class="v">2</div><div class="l"><b>Get a free mockup.</b> Within about 2 days, I email you a PDF of your site on a computer and on a phone.</div></div>
<div class="card"><div class="v">3</div><div class="l"><b>Go live.</b> Tell me what to change. When you love it, the site launches in about 7 to 10 days.</div></div>
</div>
<div class="wprice rev">
<div><div class="eyebrow">The Launch package</div><div class="wbig">$500</div><p class="muted">50% to start, 50% at launch.</p></div>
<ul class="list">
<li>One page that works on phones and computers</li>
<li>Your services, story, reviews and contact info</li>
<li>Hooked up to your own web address</li>
<li>A link preview, so your link looks good when you text it</li>
<li>2 rounds of changes before launch</li>
<li>45 days of small fixes after launch</li>
</ul>
</div>
<p class="muted rev" style="margin-top:22px">Need more pages, a contact form or something custom? Say so in the form and I'll quote it. Sites I've built include <a href="https://lawrencetotimeh.com/">lawrencetotimeh.com</a>, <a href="https://drbrandonfrye.com/" target="_blank" rel="noopener">drbrandonfrye.com</a> and <a href="https://lifereigndc.org/" target="_blank" rel="noopener">lifereigndc.org</a>.</p>
</div></section>

<section class="light lt" id="start"><div class="wrap">
<div class="sec-head rev"><div><div class="eyebrow">Your free mockup</div><h2 style="margin-top:8px">The 10 questions</h2></div></div>
<p class="lede muted rev" style="max-width:62ch"><b>Don't worry about sounding perfect.</b> Write like you're texting a friend. My job is to turn your words into a clean website. Tap “See examples” under any question for help. Your answers save on this device as you type, so you can come back later.</p>
<form class="form wform" id="webForm">
<div class="pair rev"><div><label for="w_name">Your name</label><input id="w_name" name="name" autocomplete="name" required></div><div><label for="w_biz">Business name</label><input id="w_biz" name="business"></div></div>
<div class="pair rev"><div><label for="w_email">Email</label><input id="w_email" name="email" type="email" autocomplete="email" required></div><div><label for="w_phone">Phone (optional)</label><input id="w_phone" name="phone" type="tel" autocomplete="tel"></div></div>
''' + "\n".join(_wq(i, q) for i, q in enumerate(WQ, 1)) + '''
<div class="rev"><label for="w_extra">Anything else? (optional)</label><textarea id="w_extra" name="extra" data-q="Anything else"></textarea></div>
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
<div class="rev"><button class="btn red" type="submit" id="w_send">Send my answers</button>
<p class="muted" style="font-size:13px;margin-top:12px">I use your answers only to build your mockup. No spam, and no payment until you say yes.</p></div>
<div id="w_done" class="wdone" hidden></div>
</form>
</div></section>
<style>
.wsteps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:8px}
.wsteps .v{font-family:Oswald,sans-serif;font-size:40px;color:var(--red)}
.wprice{display:grid;grid-template-columns:240px 1fr;gap:30px;align-items:start;margin-top:34px;padding:28px;border:1px solid var(--ltline)}
.wbig{font-family:Oswald,sans-serif;font-size:64px;line-height:1;margin:8px 0 6px}
.wform{max-width:760px;margin-top:26px}
.wq{padding-top:22px;border-top:1px solid var(--ltline)}
.wq label{font-family:Oswald,sans-serif;font-size:22px;letter-spacing:0;text-transform:none;color:var(--ink);margin-bottom:6px}
.wn{color:var(--red);margin-right:10px}
.wask{margin:0 0 10px;color:#4a4740}
.wex{margin:0 0 12px;font-size:15px}
.wex summary{cursor:pointer;color:var(--red);font-weight:600;font-size:14px}
.wex ul{margin:10px 0 8px;padding-left:20px;color:#4a4740}.wex li{margin:4px 0}
.wex p{margin:0;color:#4a4740}
.wform textarea{height:130px;background:#fff}
.wform input{background:#fff}
.hp{position:absolute;left:-9999px}
.wdone{padding:22px;background:#fff;border-left:4px solid var(--red)}
@media(max-width:760px){.wsteps,.wprice{grid-template-columns:1fr}}
</style>
<script>(function(){
var KEY="''' + WEB3FORMS_KEY + '''";
var f=document.getElementById('webForm');if(!f)return;
var fields=f.querySelectorAll('input:not(.hp),textarea'),SK='webq-draft';
try{var d=JSON.parse(localStorage.getItem(SK)||'{}');fields.forEach(function(el){if(d[el.id])el.value=d[el.id]})}catch(e){}
f.addEventListener('input',function(){try{var d={};fields.forEach(function(el){if(el.value)d[el.id]=el.value});localStorage.setItem(SK,JSON.stringify(d))}catch(e){}});
function v(id){var el=document.getElementById(id);return el?el.value.trim():''}
f.addEventListener('submit',function(ev){ev.preventDefault();
var who=v('w_name')+(v('w_biz')?' ('+v('w_biz')+')':'');
var body='Name: '+v('w_name')+'\\nBusiness: '+v('w_biz')+'\\nEmail: '+v('w_email')+'\\nPhone: '+v('w_phone')+'\\n';
f.querySelectorAll('textarea').forEach(function(t){body+='\\n'+t.getAttribute('data-q')+'\\n'+(t.value.trim()||'(skipped)')+'\\n'});
var done=document.getElementById('w_done'),btn=document.getElementById('w_send');
function ok(){try{localStorage.removeItem(SK)}catch(e){}done.hidden=false;done.innerHTML='<b>Got it. Thank you!</b><br>I\\'ll email you within about 2 days with your free mockup and a request for your photo.';btn.disabled=true;done.scrollIntoView({behavior:'smooth',block:'center'})}
function mail(){window.location.href='mailto:hello@lawrencetotimeh.com?subject='+encodeURIComponent('Website questions: '+who)+'&body='+encodeURIComponent(body);done.hidden=false;done.innerHTML='Your email app should open with your answers filled in. Press <b>Send</b> there to finish. Nothing opened? Email your answers to hello@lawrencetotimeh.com.'}
if(!KEY){mail();return}
btn.disabled=true;btn.textContent='Sending...';
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:KEY,subject:'Website questions: '+who,from_name:'lawrencetotimeh.com',replyto:v('w_email'),email:v('w_email'),botcheck:f.querySelector('.hp').checked,message:body})})
.then(function(r){return r.json()}).then(function(j){if(j.success){ok()}else{throw 0}})
.catch(function(){btn.disabled=false;btn.textContent='Send my answers';mail()});
});
})();</script>
''' + JOIN + FOOT

def redirect(to, canon=None):
    canon = canon if canon is not None else to.lstrip("/")
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{SITE}/{canon}"><script>location.replace("{to}")</script></head><body><p>Moved. <a href="{to}">Continue</a></p></body></html>'

# ---------------- 404 ----------------
notfound = head("Page not found · Agent Kodak", "That link didn't land. Try the free tools, the Justice for Nolan hub, or the homepage.", "404.html").replace(f'<link rel="canonical" href="{SITE}/404.html">\n', f'<base href="{SITE}/"><meta name="robots" content="noindex">\n<script>(function(){{var p=location.pathname,l=p.toLowerCase();if(p!==l){{location.replace(l+location.search+location.hash)}}}})();</script>\n') + nav("") + f"""
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">404 &middot; Page not found</div>
<h1>That link didn't land.</h1>
<p class="lede">Check the spelling, or pick where you were headed.</p>
<div class="cta"><a class="btn red" href="/tools/">Free tools</a><a class="btn ghost" href="/nolan/">Justice for Nolan</a><a class="btn ghost" href="/">Home</a></div>
</div></section>
<section class="lt"><div class="wrap"><div class="toolgrid">{toolcards(feature_first=False)}</div></div></section>
""" + FOOT

# ---------------- PRIVACY + TERMS ----------------
UPDATED = "December 1, 2026"
MAIL = f'<a data-ak-email href="mailto:{EMAIL}">{EMAIL}</a>'

def legal(file, title, desc, h1, lede, body):
    return head(f"{title} · Agent Kodak", desc, file) + nav() + f'''
<section class="dark pagehero"><div class="wrap">
<div class="eyebrow">Last updated {UPDATED}</div>
<h1>{h1}</h1>
<p class="lede">{lede}</p>
</div></section>
<section class="light"><div class="wrap"><div class="legal">
{body}
</div></div></section>
''' + FOOT

privacy = legal("privacy.html", "Privacy", "What Agent Kodak's website collects, where it goes, and what stays in your own browser.",
  "Privacy", "Short version: I don't sell your information, there are no ads, and this site uses no tracking cookies. Most tools run entirely in your browser.", f'''
<h2>Visit counts</h2>
<p>I use <a href="https://www.goatcounter.com/" target="_blank" rel="noopener">GoatCounter</a> to count visits. It uses no cookies, doesn't follow you to other sites, and doesn't store your IP address. It sees the page you visited, the site you came from, your browser type, screen size and country.</p>
<h2>When you contact me</h2>
<p>The booking form sends your name, email and message to my inbox through Web3Forms, or through your own email app. I use them only to reply to you.</p>
<h2>Lesson emails</h2>
<p>If you sign up, my email newsletter service keeps your address only to send you lessons. Every email has an unsubscribe link.</p>
<h2>The free tools</h2>
<ul class="list">
<li><b>Know Your Public Servants:</b> your address goes to the U.S. Census Bureau's address lookup, and in some cities to the city's public map service, to find your districts. I never see it or store it. Your browser holds it until you close the tab, so On the Record can fill it in for you.</li>
<li><b>Letters, records requests and the Stop Kit:</b> these are built in your browser. They're sent only when you press Send in your own email app or open an official form.</li>
<li><b>Saved progress:</b> the Teen Playbook, Records Mission and your language choice are saved in your browser. Clearing your browser data erases them.</li>
</ul>
<h2>Outside services</h2>
<p>Videos load from YouTube only when you press play. Fonts come from Google Fonts. Donations go through Cash App or PayPal, under their own privacy policies.</p>
<h2>Questions or deletion requests</h2>
<p>Email {MAIL}. See also the <a href="/terms.html">Terms</a>.</p>''')

terms = legal("terms.html", "Terms", "The plain-language terms for using Agent Kodak's free lessons and civic tools.",
  "Terms", "The lessons and tools here are free. These are the few ground rules that come with them.", f'''
<h2>Education, not legal advice</h2>
<p>I'm an educator, not an attorney. Laws vary by state and change over time. For your own situation, talk to a lawyer.</p>
<h2>Officials' information</h2>
<p>Names, districts and contact details come from public sources and can be out of date. If you spot an error, email {MAIL}.</p>
<h2>Sharing</h2>
<p>You're welcome to share and print the lessons for non-commercial education, with credit to Lawrence Totimeh Jr. (Agent Kodak). The site's code is under the <a href="https://github.com/lawrencetotimeh/lawrencetotimeh.github.io/blob/main/LICENSE" target="_blank" rel="noopener">MIT license</a>. The writing, photos and videos remain &copy; Lawrence Totimeh Jr.</p>
<h2>What you send is yours</h2>
<p>You're responsible for the letters and requests you send using these tools.</p>
<h2>No guarantees</h2>
<p>Links to other sites are there for convenience. The site is provided as-is, without warranty of any kind.</p>
<h2>Changes</h2>
<p>These terms may change. The date at the top shows the latest version. See also the <a href="/privacy.html">Privacy</a> page.</p>''')


# NOTE: never write PublicServants/ or Publicservants/ from here. On a Mac those
# are the same folder as publicservants/ and would overwrite the real tool.
pages = {
    "404.html": notfound, "index.html": home, "press.html": press, "websites.html": websites,
    "tools/index.html": tools_hub, "book/index.html": book, "support.html": support, "nolan/index.html": nolan,
    "privacy.html": privacy, "terms.html": terms,
    # old addresses keep working
    "speaking.html": redirect("/book/#talks", "book/"),
    "events.html": redirect("/book/#hosting", "book/"),
    "booking.html": redirect("/book/", "book/"),
    "contact.html": redirect_js({"#support": "/support.html", "#support-links": "/support.html"}, "/book/#request", "book/"),
    "follow-the-money.html": redirect("/about.html#other-work", "about.html"),
    "act.html": redirect("/nolan/#act", "nolan/"),
    "act/index.html": redirect("/nolan/#act", "nolan/"),
    "stop/index.html": redirect("/class/stop/", "class/stop/"),
    "records/index.html": redirect("/class/records/", "class/records/"),
    "community.html": redirect("/"), "systems.html": redirect("/"),
}
for name, html in pages.items():
    os.makedirs(os.path.dirname(os.path.join(ROOT, name)) or ROOT, exist_ok=True)
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name)
