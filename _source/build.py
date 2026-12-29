#!/usr/bin/env python3
"""
ETRUST 2027 website generator.

Edit the content in this file, then run:
    python3 _source/build.py
from the etrust-2027 folder. Every page (*.html) is regenerated with the
shared header, navigation, footer (Vision, Mission, Address, Map).
"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ settings
CONF_SHORT = "ETRUST 2027"
CONF_FULL = "International Conference on Emerging Technologies and Responsible Trustworthy AI Systems"
CONF_DATE = "2–3 April 2027"
CONF_DATE_NOTE = "Thursday & Friday"
CONF_START_ISO = "2027-04-02T09:30:00+05:30"
ORGANISER = "GRD Uttarakhand University, Dehradun, India"
MANAGER = "International Innovation and Research Foundation (IIRF)"
EMAIL = "conference@grdedu.in"
IIRF_EMAIL = "support@iirfoundation.org"
MONICA_PHONE = "+91 94570 31042"
PHONE = "+91 95711 99975"
NITISH_PHONE_2 = "+91 8290560143"
GRD_PHONE = "1800-270-1140"
GRD_EMAIL = "info@grdedu.in"
ADDRESS = "214, Rajpur Road, Dehradun 248009, Uttarakhand, India"
MAP_Q = "GRD Uttarakhand University, 214 Rajpur Road, Dehradun 248009"
MAP_EMBED = "https://maps.google.com/maps?q=" + MAP_Q.replace(" ", "+").replace(",", "%2C") + "&z=15&output=embed"
MAP_DIR = "https://www.google.com/maps/dir/?api=1&destination=" + MAP_Q.replace(" ", "+").replace(",", "%2C")
CMT_LINK = "https://cmt3.research.microsoft.com/ETRUST2027/Submission/Index"   # Microsoft CMT submission portal
PAY_LINK = "https://razorpay.me/@internationalinnovationandres"   # Razorpay payment page
GOOGLE_FORM = "https://forms.gle/izJa5ExxaFqkY4wW6"   # post-registration Google Form

# ------------------------------------------------------------------ important dates
DATES = [
 ("Call for Papers Opens", "15 November 2026"),
 ("Full Paper Submission Deadline", "15 February 2027"),
 ("Notification of Acceptance", "1 March 2027"),
 ("Early Bird Registration Deadline", "10 March 2027"),
 ("Camera-Ready Paper Submission", "20 March 2027"),
 ("Final Registration Deadline", "25 March 2027"),
 ("Conference Dates", "2–3 April 2027"),
]

# ------------------------------------------------------------------ icons
I = {
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.6"/></svg>',
 "mode": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
 "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/></svg>',
 "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg>',
 "scale": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3v18M7 21h10M5 7h14M5 7l-3 6a3 3 0 0 0 6 0L5 7Zm14 0-3 6a3 3 0 0 0 6 0l-3-6Z"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>',
 "chip": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/></svg>',
 "award": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-3 5 3-1.5-8"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9l-6-6Z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>',
 "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
 "plane": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M21 15.5 13 11V5a1.5 1.5 0 0 0-3 0v6l-8 4.5V17l8-2.5V19l-2.5 2h7L13 19v-4.5l8 2.5Z"/></svg>',
 "train": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l-2-4M15 21l2-4"/><circle cx="9" cy="14" r=".6"/><circle cx="15" cy="14" r=".6"/></svg>',
 "bus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="3" width="16" height="15" rx="3"/><path d="M4 11h16M7 21v-3M17 21v-3"/><circle cx="8" cy="14.5" r=".6"/><circle cx="16" cy="14.5" r=".6"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM5 11h14"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>',
 "handshake": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="m2 12 4-5 4 2 3-2 4 1 5 4-4 5-3-1-3 3-3-1-3-1-3-4Z"/><path d="m10 9 3 3M8 14l2 2M11 13l2 2"/></svg>',
 "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3.5 3.5M15.5 15.5 19 19M5 19l3.5-3.5M15.5 8.5 19 5"/></svg>',
 "chev": '<svg class="chev" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m1.5 3.5 3.5 3.5 3.5-3.5"/></svg>',
 "up": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 14 6-6 6 6"/></svg>',
}

# ------------------------------------------------------------------ navigation
NAV = [
 ("Home", "index.html"),
 ("Committee", [
   ("Organizing Committee", "organizing-committee.html"),
   ("International Advisory Board", "international-advisory-board.html"),
   ("National Advisory Board", "national-advisory-board.html"),
   ("Technical Program Committee", "technical-committee.html"),
 ]),
 ("Keynote / Guest Speakers", "keynote-speakers.html"),
 ("Paper Submission", [
   ("Instructions for Authors", "instructions-for-authors.html"),
   ("Call for Papers", "call-for-papers.html"),
   ("Important Dates", "important-dates.html"),
   ("Submission Form", "submission.html"),
   ("Registration", "registration.html"),
   ("Publication", "publication.html"),
 ]),
 ("Call for Sponsors", "sponsors.html"),
 ("Venue", [
   ("Conference Venue", "venue.html"),
   ("Explore Dehradun", "explore-dehradun.html"),
   ("Transportation", "transportation.html"),
   ("Visa", "visa.html"),
 ]),
 ("Contact Us", "contact.html"),
]

TICKER = [
 f'Call for Papers opens 15 November 2026 — <a href="call-for-papers.html">explore the conference tracks</a>',
 f'{CONF_SHORT} · {CONF_DATE} · GRD Uttarakhand University, Dehradun',
 'Full paper submission deadline: 15 February 2027',
 'Early bird registration closes 10 March 2027',
 'Hybrid conference — participate online or offline',
 'Papers must follow the Springer template · Similarity index must not exceed 10%',
 'IIRF members: concession of INR 500 / USD 5 (offline) and INR 300 / USD 3 (online)',
 'Best Paper Certificate for the top submission',
 f'Queries: <a href="mailto:{EMAIL}">{EMAIL}</a>',
]

def esc(s): return html.escape(s, quote=True)

def nav_html(current):
    out = ['<ul class="menu" id="menu">']
    for label, target in NAV:
        if isinstance(target, list):
            active = any(t == current for _, t in target)
            out.append(f'<li class="{"is-active" if active else ""}"><button type="button" aria-haspopup="true" aria-expanded="false">{label}{I["chev"]}</button><ul class="sub">')
            for sl, st in target:
                cur = ' aria-current="page"' if st == current else ''
                out.append(f'<li><a href="{st}"{cur}>{sl}</a></li>')
            out.append('</ul></li>')
        else:
            active = target == current
            cur = ' aria-current="page"' if active else ''
            out.append(f'<li class="{"is-active" if active else ""}"><a href="{target}"{cur}>{label}</a></li>')
    out.append('</ul>')
    return "".join(out)

def header(current):
    tick = "".join(f"<span>{t}</span>" for t in TICKER)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="ticker" role="region" aria-label="Announcements"><div class="ticker__label">Updates</div><div class="ticker__track">{tick}</div></div>
<header class="brandbar">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{CONF_SHORT} home">
      <img src="assets/img/logos/etrust-mark.png" alt="ETRUST emblem" width="53" height="64">
      <img class="etrust-logo" src="assets/img/logos/etrust-logo.jpg" alt="ETRUST — International Conference on Emerging Technologies and Responsible Trustworthy AI Systems" width="1428" height="571">
    </a>
    <div class="partners">
      <span class="lbl">Organised by</span>
      <a href="https://grdedu.in/" target="_blank" rel="noopener"><img src="assets/img/logos/grd-a.svg" alt="GRD Uttarakhand University" width="118" height="58"></a>
      <span class="sep" aria-hidden="true"></span>
      <span class="lbl">Managed &amp;<br>supported by</span>
      <a href="https://iirfoundation.org/" target="_blank" rel="noopener"><img src="assets/img/logos/iirf.png" alt="International Innovation and Research Foundation (IIRF)" width="98" height="58"></a>
    </div>
  </div>
</header>
<nav class="nav" aria-label="Main">
  <div class="wrap">
    {nav_html(current)}
    <a class="nav__cta" href="registration.html">Register Now {I["arrow"]}</a>
    <button class="burger" type="button" aria-label="Open menu" aria-controls="menu" aria-expanded="false"><span></span></button>
  </div>
</nav>'''

MISSION = [
 ("Master Emerging Technologies", "Equip students with advanced skills in AI, quantum computing, automation, and robotics."),
 ("Champion India Next", "Position graduates to lead the nation’s healthcare, agriculture, digital and industrial transformation."),
 ("Nurture Visionary Founders", "Foster an entrepreneurial ecosystem that turns academic research into real-world ventures."),
 ("Drive Innovation", "Fuel regional and global growth through launching technology centres and research initiatives."),
 ("Solve Global Challenges", "Apply modern technological solutions to critical sustainability and societal issues."),
]

def footer():
    mission = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in MISSION)
    return f'''<footer class="footer">
  <div class="vm">
    <div class="wrap">
      <div>
        <span class="eyebrow">Our Vision</span>
        <h3>Vision</h3>
        <p>To be a distinguished Centre of Excellence in ethical education, research and entrepreneurship, nurturing scientists, engineers, and leaders through holistic development and contributing to the sustainable advancement of society and the world.</p>
      </div>
      <div>
        <span class="eyebrow">Our Mission</span>
        <h3>Mission</h3>
        <ul class="mission">{mission}</ul>
      </div>
    </div>
  </div>
  <div class="f-main">
    <div class="wrap">
      <div class="f-brand">
        <div class="name">ETRUST <b>2027</b></div>
        <p>{CONF_FULL}. Organised by {ORGANISER}; managed and supported by {MANAGER}.</p>
        <div class="chip-logos">
          <span class="chip-etrust"><img src="assets/img/logos/etrust-mark.png" alt="ETRUST emblem"><img class="etrust-logo" src="assets/img/logos/etrust-logo.jpg" alt="ETRUST — International Conference on Emerging Technologies and Responsible Trustworthy AI Systems" width="1428" height="571"></span>
          <span><img src="assets/img/logos/grd-a.svg" alt="GRD Uttarakhand University"></span>
          <span><img src="assets/img/logos/iirf.png" alt="IIRF"></span>
        </div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="organizing-committee.html">Committee</a></li>
          <li><a href="keynote-speakers.html">Keynote Speakers</a></li>
          <li><a href="call-for-papers.html">Call for Papers</a></li>
          <li><a href="important-dates.html">Important Dates</a></li>
          <li><a href="registration.html">Registration</a></li>
          <li><a href="explore-dehradun.html">Explore Dehradun</a></li>
          <li><a href="sponsors.html">Call for Sponsors</a></li>
          <li><a href="contact.html">Contact Us</a></li>
        </ul>
      </div>
      <div>
        <h4>Address</h4>
        <ul class="addr">
          <li>{I["pin"]}<span>GRD Uttarakhand University<br>{ADDRESS}</span></li>
          <li>{I["phone"]}<a href="tel:18002701140">{GRD_PHONE}</a></li>
          <li>{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{I["mail"]}<a href="mailto:{IIRF_EMAIL}">{IIRF_EMAIL}</a></li>
          <li>{I["phone"]}<a href="tel:+919457031042">{MONICA_PHONE}</a></li>
        </ul>
      </div>
      <div>
        <h4>Find Us</h4>
        <div class="f-map"><iframe title="Map: GRD Uttarakhand University, Dehradun" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
        <a class="dir" href="{MAP_DIR}" target="_blank" rel="noopener">Get Directions {I["arrow"]}</a>
      </div>
    </div>
  </div>
  <div class="f-bottom"><div class="wrap"><span>© Copyright International Innovation and Research Foundation (IIRF). All rights reserved.</span><span>{CONF_SHORT} · {ORGANISER}</span></div></div>
</footer>
<a class="totop" href="#top" aria-label="Back to top">{I["up"]}</a>
<script src="assets/js/main.js"></script>'''

# CSS cache version per page (bump a page's number when its styling changes, so Hostinger's CDN serves the new style.css)
CSS_VER_DEFAULT = "16"
CSS_VER = {"registration.html": "19"}

def page(file, title, desc, body, current=None, banner=None):
    current = current or file
    ban = ""
    if banner:
        h1, sub, crumbs = banner
        crumb = '<a href="index.html">Home</a>' + "".join(f'<span aria-hidden="true">/</span><span>{c}</span>' for c in crumbs)
        ban = f'''<section class="banner"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">{crumb}</nav><h1>{h1}</h1>{f"<p>{sub}</p>" if sub else ""}</div></section>'''
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add("js")</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="assets/img/logos/etrust-wordmark.png">
<meta name="theme-color" content="#FBF6E4">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=Plus+Jakarta+Sans:ital,wght@0,300..800;1,400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={CSS_VER.get(file, CSS_VER_DEFAULT)}">
</head>
<body id="top">
{header(current)}
<main id="main">
{ban}
{body}
</main>
{footer()}
</body>
</html>
'''
    with open(os.path.join(ROOT, file), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", file)

# ------------------------------------------------------------------ helpers
def initials(name):
    parts = [p for p in name.replace(".", " ").replace("(", " ").replace(")", " ").split()
             if p.lower() not in ("dr", "prof", "mr", "ms", "mrs", "professor")]
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else "")).upper()

# ------------------------------------------------------------------ LinkedIn + photos
# _source/people-links.csv  ->  name, linkedin_url, photo
#   linkedin_url : the person's exact LinkedIn profile (https://www.linkedin.com/in/...)
#                  left blank -> the card opens a LinkedIn people-search for that name
#   photo        : an image file placed in assets/img/people/ (overrides the default)
import csv, urllib.parse
PEOPLE = {}
_csv = os.path.join(ROOT, "_source", "people-links.csv")
if os.path.exists(_csv):
    with open(_csv, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            PEOPLE[(row.get("name") or "").strip()] = {k: (v or "").strip() for k, v in row.items()}

LI_SVG = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>'
_INST = ("universit", "institut", "college", "iit", "nit", "school", "ministry", "foundation", "dell", "academy", "campus")

def li_url(name, org=""):
    d = PEOPLE.get(html.unescape(name), {})
    if d.get("linkedin_url"):
        return d["linkedin_url"], True
    clean = " ".join(w for w in html.unescape(name).replace(".", " ").split() if w.lower() not in ("dr", "prof", "professor", "mr", "ms", "mrs"))
    inst = ""
    for seg in html.unescape(re_strip(org or "")).split(","):
        if any(k in seg.lower() for k in _INST):
            inst = seg.strip(); break
    q = (clean + " " + inst).strip()
    return "https://www.linkedin.com/search/results/people/?keywords=" + urllib.parse.quote(q), False

def re_strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t)

def cmt(text):
    return f'<a href="{CMT_LINK}" target="_blank" rel="noopener">{text}</a>'

def photo_for(name, img):
    d = PEOPLE.get(html.unescape(name), {})
    return d.get("photo") or img

def li_link(name, org=""):
    url, exact = li_url(name, org)
    return f'<a class="li-link" href="{esc(url)}" target="_blank" rel="noopener" aria-label="{esc(html.unescape(name))} on LinkedIn" title="View on LinkedIn"><span class="li-badge">{LI_SVG}</span></a>'

def avatar(name, img=None):
    if img:
        return f'<div class="avatar"><img src="assets/img/people/{img}" alt="{esc(name)}" loading="lazy"></div>'
    return ""

def person(name, role=None, org=None, email=None, img=None):
    r = f'<div class="role">{role}</div>' if role else ""
    o = f'<div class="org">{org}</div>' if org else ""
    m = f'<a class="mail" href="mailto:{email}">{I["mail"].replace("<svg", "<svg width=14 height=14")}{email}</a>' if email else ""
    return f'<article class="person{" person--photo" if photo_for(name, img) else " person--noimg"} reveal">{avatar(name, photo_for(name, img))}<h3>{name}</h3>{r}{o}{m}</article>'

def lp(name, aff, img=None):
    return f'<article class="lp{"" if photo_for(name, img) else " lp--noimg"}" data-person>{avatar(name, photo_for(name, img))}<div><h3>{name}</h3><p>{aff}</p></div></article>'

def tier(title, inner, center=True):
    return f'<div class="tier"><div class="tier__title"><h2>{title}</h2></div><div class="people{" people--center" if center else ""}">{inner}</div></div>'

def note(text, teal=False):
    return f'<div class="note{" note--teal" if teal else ""}">{I["info"]}<div>{text}</div></div>'

def cta(title="Be part of ETRUST 2027", text="Submit your original research and join researchers, academicians and industry professionals in Dehradun.", b1=("Call for Papers", "call-for-papers.html"), b2=("Register", "registration.html")):
    return f'''<section class="section--tight section"><div class="wrap"><div class="cta reveal"><div><h2>{title}</h2><p>{text}</p></div><div class="btns"><a class="btn btn--gold" href="{b1[1]}">{b1[0]} {I["arrow"]}</a><a class="btn btn--light" href="{b2[1]}">{b2[0]}</a></div></div></div></section>'''

def announce(title, text, icon="mic", extra=""):
    return f'''<section class="section"><div class="wrap"><div class="announce reveal"><div class="seal-mini">{I[icon]}</div><span class="tba">TO BE ANNOUNCED</span><h2 style="margin-top:16px">{title}</h2><p>{text}</p>{extra}</div></div></section>'''

# ================================================================== PAGES

# ------------------------------------------------------------------ HOME
TRACKS = [
 ("Responsible and Trustworthy AI", "shield", ["Responsible AI Frameworks and Architectures", "Trustworthy AI Design and Development", "Human-Centred AI", "AI Transparency and Accountability"]),
 ("Explainable and Fair AI", "eye", ["Explainable Artificial Intelligence (XAI)", "Interpretable Machine Learning", "Algorithmic Fairness and Bias Mitigation", "Explainable AI Decision-Making"]),
 ("AI Safety, Security and Privacy", "lock", ["AI Safety and Risk Assessment", "Robust and Reliable AI Systems", "Secure and Privacy-Preserving AI", "Adversarial Machine Learning"]),
 ("Responsible AI in Emerging Technologies", "chip", ["Trustworthy AI in IoT and Cyber-Physical Systems", "Responsible AI in Robotics and Autonomous Systems", "Trustworthy AI in Edge and Cloud Computing", "Responsible Generative AI and Large Language Models"]),
 ("Interdisciplinary Innovations and Future Research Directions", "globe", [
   "<b>Healthcare:</b> Responsible AI in Healthcare, Medical Diagnostics and Clinical Decision Support",
   "<b>FinTech:</b> Trustworthy AI in Financial Services, Banking and Risk Management",
   "<b>EdTech:</b> Responsible AI in Education, Learning Analytics and Intelligent Tutoring",
   "<b>Agriculture:</b> Trustworthy AI in Precision Agriculture and Smart Farming",
   "<b>Management:</b> Responsible AI in Business Management, Decision-Making and Operations",
   "<b>Law:</b> AI Ethics, Legal Frameworks, Regulation and AI Governance",
   "<b>Sustainability:</b> Responsible AI for Environmental Monitoring and Sustainable Development",
   "<b>Social Sciences:</b> AI, Society, Human Behaviour and Responsible Innovation"]),
]

home_tracks = "".join(
  f'<a class="card reveal" href="call-for-papers.html" style="text-decoration:none"><div class="icon">{I[ic]}</div><div class="track__no">Track {i+1:02d}</div><h3>{t}</h3><p>{len(items)} research themes {I["arrow"].replace("<svg", "<svg width=14 height=14 style=vertical-align:-2px")}</p></a>'
  for i, (t, ic, items) in enumerate(TRACKS))

roadmap = "".join(f'<li class="reveal{" is-key" if d == "Conference Dates" else ""}"><span class="rm-dot"></span><span class="rm-date">{w}</span><span class="rm-what">{d}</span></li>' for d, w in DATES)

home = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">International Conference · Hybrid Mode</span>
      <h1>Emerging Technologies &amp; <em>Responsible, Trustworthy</em> AI Systems</h1>
      <div class="hero__acr">ETRUST <i>2027</i></div>
      <p class="hero__lead">Where rigorous research meets responsible innovation — two days of ideas, scholarship and collaboration in the Doon Valley, at the foothills of the Himalayas.</p>
      <div class="hero__meta">
        <div class="meta"><span class="meta__ic">{I["cal"]}</span><div><small>When</small><strong>{CONF_DATE}</strong></div></div>
        <div class="meta"><span class="meta__ic">{I["pin"]}</span><div><small>Where</small><strong>Dehradun, Uttarakhand, India</strong></div></div>
        <div class="meta"><span class="meta__ic">{I["mode"]}</span><div><small>Mode</small><strong>Online &amp; Offline</strong></div></div>
      </div>
      <div class="hero__btns">
        <a class="btn btn--gold" href="call-for-papers.html">Call for Papers {I["arrow"]}</a>
        <a class="btn btn--line" href="registration.html">Registration &amp; Fees</a>
      </div>
      <div class="hero__org">
        <div>Organised by<b>GRD Uttarakhand University, Dehradun</b></div>
        <div>Managed &amp; Supported by<b>International Innovation and Research Foundation (IIRF)</b></div>
      </div>
    </div>
    <div class="seal" aria-hidden="true">
      <div class="seal__ring"></div>
      <div class="seal__ring seal__ring--2"></div>
      <svg class="orbit" viewBox="0 0 400 400"><defs><path id="circ" d="M200,200 m-176,0 a176,176 0 1,1 352,0 a176,176 0 1,1 -352,0"/></defs><text font-family="Plus Jakarta Sans, sans-serif" font-size="10.6" font-weight="700" fill="#A87A12"><textPath href="#circ" textLength="1098" lengthAdjust="spacing">INTERNATIONAL CONFERENCE ON EMERGING TECHNOLOGIES AND RESPONSIBLE TRUSTWORTHY AI SYSTEMS ✦ ETRUST 2027 ✦</textPath></text></svg>
      <div class="seal__ring seal__ring--3"></div>
      <div class="seal__core"><div class="seal__lockup"><img class="seal__mark" src="assets/img/logos/etrust-mark.png" alt=""><img class="seal__word" src="assets/img/logos/etrust-logo.jpg" alt=""></div></div>
      <div class="seal__badge seal__badge--a"><b>2–3 April</b>2027 · Dehradun</div>
      <div class="seal__badge seal__badge--b"><b>Springer</b>Template format</div>
    </div>
  </div>
</section>

<section class="countdown" aria-label="Countdown to the conference">
  <div class="wrap">
    <div class="countdown__intro"><span class="eyebrow">The Countdown Has Begun</span><strong>{CONF_DATE} · GRD Uttarakhand University, Dehradun</strong></div>
    <div class="countdown__clock" data-countdown="{CONF_START_ISO}">
      <div><b data-cd="d">--</b><span>Days</span></div>
      <div><b data-cd="h">--</b><span>Hours</span></div>
      <div><b data-cd="m">--</b><span>Minutes</span></div>
      <div><b data-cd="s">--</b><span>Seconds</span></div>
    </div>
    <a class="btn btn--gold" href="important-dates.html">Key Dates {I["arrow"]}</a>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">About the Conference</span>
      <h2 style="font-family:var(--serif);font-size:clamp(30px,3.4vw,46px);margin:12px 0 18px">About ETRUST</h2>
      <p class="lead">The International Conference on Emerging Technologies and Responsible Trustworthy AI Systems (ETRUST) is an international academic conference with a specialised focus on the design, evaluation and responsible integration of Artificial Intelligence in emerging technological systems.</p>
      <p>Its unique academic focus lies in addressing the challenges of making AI systems transparent, explainable, fair, secure, privacy-preserving, reliable and accountable. The conference encourages research that goes beyond the development of AI models and examines how responsible AI principles can be implemented and validated in practical technological applications.</p>
      <p>ETRUST also welcomes research on emerging technologies such as IoT, intelligent systems and advanced computing, where the central research contribution relates directly to responsible and trustworthy AI. The conference aims to promote original, rigorous and technically sound research that advances the development and responsible use of AI systems, while providing a focused platform for academic exchange and collaboration among researchers, academicians and industry professionals.</p>
      <div class="focus">
        <span class="chip">Explainable AI</span><span class="chip">Responsible Machine Learning</span><span class="chip">AI Safety</span><span class="chip">Algorithmic Fairness</span><span class="chip">AI Security</span><span class="chip">Privacy-Preserving AI</span><span class="chip">Responsible AI Governance</span>
      </div>
    </div>
    <div class="reveal">
      <div class="grid g2">
        <div class="card"><div class="icon">{I["eye"]}</div><h3>Transparent</h3><p>AI whose decisions can be explained, interpreted and audited.</p></div>
        <div class="card"><div class="icon">{I["scale"]}</div><h3>Fair</h3><p>Systems that detect and mitigate bias across people and contexts.</p></div>
        <div class="card"><div class="icon">{I["lock"]}</div><h3>Secure &amp; Private</h3><p>Robust against attack, respectful of personal data.</p></div>
        <div class="card"><div class="icon">{I["shield"]}</div><h3>Accountable</h3><p>Reliable AI backed by responsible governance.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="band" aria-label="Conference at a glance">
  <div class="wrap">
    <div class="stat reveal"><b>05</b><span>Thematic tracks</span></div>
    <div class="stat reveal"><b>2+</b><span>Reviewers per paper</span></div>
    <div class="stat reveal"><b>≤10%</b><span>Similarity index</span></div>
    <div class="stat reveal"><b>2 Days</b><span>2–3 April 2027</span></div>
  </div>
</section>

<section class="section section--paper">
  <div class="wrap split split--top">
    <div class="collage reveal">
      <img class="c1" src="assets/img/campus/grd-campus.jpg" alt="GRD Uttarakhand University campus, Dehradun">
      <img class="c2" src="assets/img/campus/grd-library.webp" alt="Students in the GRD library">
      <img class="c3" src="assets/img/campus/grd-study.webp" alt="Students studying at GRD">
      <div class="stamp"><b>1989</b><small>Legacy since</small></div>
    </div>
    <div class="reveal">
      <span class="eyebrow">The Host Institution</span>
      <h2 style="font-family:var(--serif);font-size:clamp(30px,3.4vw,44px);margin:12px 0 18px">About GRD Uttarakhand University, Dehradun</h2>
      <p class="lead">GRD Uttarakhand University, Dehradun, traces its educational legacy to 1989, when it was established as GRD Institute of Management and Technology under the Guru Ram Dass Educational Trust. The institution has developed with a focus on professional education, academic development and skill-oriented learning.</p>
      <p>Recognized among the top 10 colleges in Dehradun, GRD Uttarakhand University ensures that its highly qualified faculty provides exceptional education and training, focusing on academic excellence and holistic development. The institution encourages participation in personality development programs, competitions, and creative arts to foster confidence and self-growth in its students.</p>
      <p>The institution aims to strengthen research in emerging technologies and promote the integration and application of Artificial Intelligence across academic disciplines and industry sectors. Its research vision encourages interdisciplinary collaboration, practical AI applications and technology-driven solutions in education, healthcare, engineering, business and other fields.</p>
      <p>In this context, the International Conference on Emerging Technologies and Responsible Trustworthy AI Systems (ETRUST 2027) provides an important academic platform aligned with the institution’s research aspirations. ETRUST focuses on the design, development, evaluation and responsible application of AI systems, with emphasis on transparency, explain-ability, fairness, security, reliability, privacy and accountability.</p>
      <p>By hosting ETRUST 2027, GRD aims to encourage high-quality research, foster international academic collaboration and promote the responsible integration of AI into emerging technological systems. The conference reflects the importance of advancing innovation while ensuring that trust, ethical responsibility and societal relevance remain central to technological progress.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head head--center reveal"><span class="eyebrow">Call for Papers</span><h2>Conference Tracks</h2><p>Original research contributions are invited in, but not limited to, the following thematic tracks.</p></div>
    <div class="grid g3">{home_tracks}
      <a class="card reveal" href="important-dates.html" style="text-decoration:none;background:var(--ink);border-color:var(--ink)"><div class="icon">{I["cal"]}</div><div class="track__no">Timeline</div><h3 style="color:#fff">Important Dates</h3><p style="color:#d9d2bd">Submission deadlines, notifications and registration — all key dates in one place. {I["arrow"].replace("<svg", "<svg width=14 height=14 style=vertical-align:-2px")}</p></a>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="wrap">
    <div class="head head--center reveal"><span class="eyebrow">Mark Your Calendar</span><h2>The Road to ETRUST 2027</h2><p>Seven milestones, one destination — Dehradun, 2–3 April 2027.</p></div>
    <ol class="roadmap">{roadmap}</ol>
    <div style="text-align:center;margin-top:36px" class="reveal"><a class="btn btn--line" href="important-dates.html">View All Important Dates {I["arrow"]}</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head head--center reveal"><span class="eyebrow">Why Attend</span><h2>More Than a Conference</h2><p>A focused forum for scholars, practitioners and innovators shaping the future of trustworthy AI.</p></div>
    <div class="grid g4 why">
      <div class="card reveal"><div class="icon">{I["mic"]}</div><h3>Present</h3><p>Share original research before an international audience — on campus or online.</p></div>
      <div class="card reveal"><div class="icon">{I["doc"]}</div><h3>Publish</h3><p>Accepted and presented papers will be published with a reputed publication partner — <span class="tba">TBA</span>.</p></div>
      <div class="card reveal"><div class="icon">{I["users"]}</div><h3>Connect</h3><p>Meet researchers, academicians and industry leaders from across India and the world.</p></div>
      <div class="card reveal"><div class="icon">{I["award"]}</div><h3>Be Recognised</h3><p>Presentation certificates for every presenter and a Best Paper Certificate for the finest work.</p></div>
    </div>
  </div>
</section>

<section class="section section--doon">
  <div class="wrap">
    <div class="split doon-teaser">
      <div class="reveal">
        <span class="eyebrow">Beyond the Conference</span>
        <h2 class="h-serif">Discover Dehradun</h2>
        <p class="lead">Nestled between the Himalayan foothills and the Shivalik range, Dehradun is a city of misty hills, forest trails, monasteries and colonial heritage — with Mussoorie, the ‘Queen of the Hills’, just an hour away.</p>
        <p>Extend your stay and explore the best of the Doon Valley with our curated visitor’s guide.</p>
        <a class="btn btn--dark" href="explore-dehradun.html" style="margin-top:8px">Explore the Dehradun Guide {I["arrow"]}</a>
      </div>
      <div class="doon-mosaic reveal">
        <figure class="m1"><img src="assets/img/doon/robbers-cave.jpg" alt="Robber’s Cave, Dehradun" loading="lazy"><figcaption>Robber’s Cave</figcaption></figure>
        <figure class="m2"><img src="assets/img/doon/fri.jpg" alt="Forest Research Institute" loading="lazy"><figcaption>Forest Research Institute</figcaption></figure>
        <figure class="m3"><img src="assets/img/doon/mussoorie.jpg" alt="Mussoorie" loading="lazy"><figcaption>Mussoorie</figcaption></figure>
      </div>
    </div>
  </div>
</section>

<section class="section section--cream">
  <div class="wrap">
    <div class="head head--center reveal"><span class="eyebrow">Organisers</span><h2>Organised &amp; Supported By</h2></div>
    <div class="logos reveal">
      <div class="logo-tile logo-tile--brand"><div class="tile-brand"><img src="assets/img/logos/etrust-mark.png" alt="ETRUST emblem"><img class="etrust-logo" src="assets/img/logos/etrust-logo.jpg" alt="ETRUST — International Conference on Emerging Technologies and Responsible Trustworthy AI Systems" width="1428" height="571"></div><span>The Conference</span></div>
      <div class="logo-tile"><img src="assets/img/logos/grd-a.svg" alt="GRD Uttarakhand University"><span>Organised by</span></div>
      <div class="logo-tile"><img src="assets/img/logos/iirf.png" alt="IIRF"><span>Managed &amp; Supported by</span></div>
    </div>
  </div>
</section>
{cta()}
'''
page("index.html", f"{CONF_SHORT} | {CONF_FULL}", f"{CONF_FULL} (ETRUST 2027), {CONF_DATE}, organised by {ORGANISER}; managed and supported by IIRF.", home)

# ------------------------------------------------------------------ COMMITTEE
patrons = tier("Chief Patron", person("Inderjeet Singh Oberoi", "Chairman", "GRD Uttarakhand University, Dehradun, Uttarakhand, India", "chairman@grdedu.in", "inderjeet.webp"))
patrons += tier("Patrons", "".join([
  person("Prof (Dr.) Manish Prateek", "Vice Chancellor", "GRD Uttarakhand University", "vc@grdedu.in", "manish.webp"),
  person("Gurmukh Singh Oberoi", "Vice Chairman", "GRD Uttarakhand University", "gurmukh.oberoi@grdedu.in", "gurmukh.webp"),
  person("Prabhjee Singh Oberoi", "Vice President", "GRD Uttarakhand University", "vp@grdedu.in", "prabhjee.webp"),
]))
patrons += tier("General Chairs", "".join([
  person("Dr. Milan Tuba", "General Chair", "Vice Rector for International Relations, Singidunum University, Serbia", None, "tuba.jpeg"),
  person("Dr. João Manuel R. S. Tavares", "General Chair", "Faculdade de Engenharia da Universidade do Porto, Portugal", None, "tavares.jpg"),
]))
patrons += tier("Conference Chairs", "".join([
  person("Jasmeet Singh Kalra", "Vice President", "GRD Uttarakhand University", "vicepresident@grdedu.in", "jasmeet.webp"),
  person("Prof (Dr.) Pankaj Chaudhary", "Pro Vice Chancellor", "GRD Uttarakhand University", "pvc@grdedu.in", "pankaj.webp"),
  person("Mr. Aashish Goswami", "Founder &amp; Director", "International Innovation and Research Foundation (IIRF)", None, "aashish.jpeg"),
]))
patrons += tier("Organising Secretaries", "".join([
  person("Dr. Monika Tyagi", "Organizing Secretary", "GRD Uttarakhand University", None, "monika.jpg"),
  person("Mr. Nitish Mathath", "Organizing Secretary", "IIRF", None, "nitish.webp"),
]))
G = "GRDUU, Dehradun"
subcom = [
 ("Co-Organising Secretaries", [f"Mr. J. P. Singh, {G}", f"Dr. Anju Sharma, {G}", f"Mrs. Manushi Khatri, {G}", f"Mr. Lalit Mohan Joshi, {G}"]),
 ("Publication, Review &amp; Paper Management Committee", ["Dr. H. V. Mhetre, BV(DU) COE, Pune", "Dr. Rakhi Mutha, Senior Member-IEEE", f"Dr. Monika Rani, {G}", f"Mr. Lalit Mohan Joshi, {G}"]),
 ("Technical Program &amp; Session Organizing Committee", ["Dr. Rakhi Mutha, Senior Member-IEEE", f"Dr. Monika Rani, {G}", f"Mrs. Manushi Khatri, {G}", f"Mr. Lalit Mohan Joshi, {G}"]),
 ("Sponsorship, Funding &amp; Industry Relations Committee", [f"Dr. Bhawna Sindhwani, {G}"]),
 ("Registration, Finance &amp; Accounts Committee", [f"Dr. Garima Kaushik, {G}", f"Mrs. Nandini Uniyal, {G}"]),
 ("Hospitality and Accommodation Committee", [f"Dr. Ashutosh Sharma, {G}"]),
 ("Media, Rapporteur, Certificates &amp; Publicity Committee", [f"Mr. Rohit Tyagi, {G}"]),
 ("Press Release Committee", [f"Ms. Nupur Badola, {G}"]),
 ("IT, Website &amp; Digital Support Committee", [f"Mr. Mayank Mittal, {G}"]),
 ("Overall Stage Management Committee", [f"Mrs. Yamini Semwal, {G}", f"Dr. Bhanu Chadha, {G}"]),
]
subhtml = "".join(f'<div class="cm reveal"><h3>{a}</h3><span>{"".join(f"<i>{x}</i>" for x in b)}</span></div>' for a, b in subcom)
org_body = f'''<section class="section"><div class="wrap">{patrons}
<div class="tier"><div class="tier__title"><h2>Organizing Committee</h2></div>
<style>.committee--names .cm{{flex-direction:column;justify-content:flex-start;align-items:flex-start;gap:8px}}.committee--names .cm span{{text-align:left}}.committee--names .cm i{{display:block;font-style:normal}}</style>
<div class="committee committee--names">{subhtml}</div></div>
</div></section>{cta("Explore the advisory boards", "Meet the international and national experts guiding ETRUST 2027.", ("International Advisory Board", "international-advisory-board.html"), ("National Advisory Board", "national-advisory-board.html"))}'''
page("organizing-committee.html", f"Organizing Committee | {CONF_SHORT}", "Chief Patron, Patrons, Chairs and the Organizing Committee of ETRUST 2027.", org_body,
     banner=("Organizing Committee", "The leadership guiding ETRUST 2027 at GRD Uttarakhand University, Dehradun, with IIRF.", ["Committee", "Organizing Committee"]))

def board_page(file, title, sub, members, crumb):
    items = "".join(f'<article class="lp lp--noimg" data-person><div><h3>{n}</h3><p>{a}</p></div></article>' for n, a, img in members)  # names only, no photos
    body = f'''<section class="section"><div class="wrap">
<div class="filter"><input type="search" placeholder="Search by name, institution or country…" aria-label="Search members" data-filter><span class="count" data-count>{len(members)} members</span></div>
<div class="list-people">{items}</div></div></section>'''
    page(file, f"{title} | {CONF_SHORT}", f"{title} of {CONF_FULL} (ETRUST 2027).", body, banner=(title, sub, ["Committee", crumb]))

IAB = [
 ("Dr. R.A. Thakur", "King Khalid University, Saudi Arabia", None),
 ("Dr. Waralak V. Siricharoen", "Faculty of Information and Communication Technology, Silpakorn University, Thailand", None),
 ("Prof. Arun Patil", "Vice Chancellor, DY Patil University, Pune", None),
 ("Prof. Miroslav Skoric", "Amateur radio instructor &amp; Promoter, Ministry of Telecommunications, Serbia", None),
 ("Prof. Vassilis C. Gerogiannis", "Head, Dept. of Digital Systems, University of Thessaly, Greece", "gerogiannis.jpg"),
 ("Prof. Rashid Mehmood", "Faculty of Computer and Information Systems, Islamic University of Madinah, Saudi Arabia", None),
 ("Dr. Rabeb Touati", "Laboratory of Human Genetics, Faculty of Medicine of Tunis, Tunis, Tunisie", None),
 ("Dr. Sameer K. Rohadia", "BI Developer &amp; IT Trainer, Hannover, Germany", "rohadia.png"),
 ("Prof. Mike Hinchey", "Professor of Software Engineering, University of Limerick, Ireland", "hinchey.webp"),
 ("Prof. Valentina Emilia Balas", "“Aurel Vlaicu” University of Arad, Romania", None),
 ("Prof. João Manuel R. S. Tavares", "Faculdade de Engenharia da Universidade do Porto, Portugal", None),
 ("Prof. Milan Tuba", "Vice Rector for International Relations, Singidunum University, Serbia", "tuba.jpeg"),
 ("Professor Nahid Fatima", "Professor, Prince Sultan University, Riyadh, Saudi Arabia", None),
 ("Shazia Ziauddin Shaikh", "Assistant Professor, Department of Computer Science, King Khalid University, Saudi Arabia", None),
 ("Md. Sabir Hossain", "Assistant Professor, Department of Computer Science &amp; Engineering, Chittagong University of Engineering and Technology (CUET), Bangladesh", None),
 ("Ms. Nazmun Nessa Moon", "Associate Professor, Department of CSE, Daffodil International University, Bangladesh", None),
 ("Merhawit Berhane Teklu", "Research Professor, Pusan National University, South Korea", None),
 ("Suhail Razeeth", "Lecturer, South Eastern University of Sri Lanka", None),
]
board_page("international-advisory-board.html", "International Advisory Board", "Distinguished academicians and researchers from around the world advising ETRUST 2027.", IAB, "International Advisory Board")

NAB = [
 ("Dr Manikandan Thirumalaisamy", "Professor, Department of CSBS, Rajalakshmi Institute, Tamil Nadu", None),
 ("Dr. Amit Jain", "Professor, Computer Science and Engineering, OP Jindal University, Raigarh", None),
 ("Dr. Amit Kumar Goyal", "Professor, CSE, Chandigarh University, Mohali", None),
 ("Dr. Ashish Mishra", "Professor, Computer Science and Engineering, Gyan Ganga Institute of Technology and Sciences, Jabalpur", None),
 ("Dr. Fateh Bahadur Kunwar", "Dean Academics, Greater Noida Institute of Technology, Greater Noida", None),
 ("Dr. Pravin R. Kshirsagar", "Professor &amp; Dean (R&amp;D), JDCOEM", None),
 ("Prof. Kamal Kant Dwivedi", "President, Global Academy of Doctorate, Noida", "dwivedi.webp"),
 ("Dr. S. Neduncheliyan", "Dean, School of Computing, Rajalakshmi Institute of Technology, Chennai, Tamil Nadu", "neduncheliyan.webp"),
 ("Dr. Suman Madan", "Professor, ATLAS Skill Tech University", None),
 ("Naresh Kumar", "Professor, Maharaja Surajmal Institute of Technology, New Delhi", None),
 ("Praveen Kumar Mannepalli", "Professor, Department of Computer Science and Engineering, Chandigarh University", None),
 ("Prof. Dr. Kailasnath Sutar", "Professor &amp; Head, Department of Mechanical Engineering, Bharti Vidyapeeth (DU) College of Engineering, Pune", None),
 ("Prof. Dr. Rajesh Prasad", "Principal, BV(DU) College of Engineering, Pune", None),
 ("Prof. Pradeep Kumar Bhatia", "Department of CSE, Guru Jambheswar University, Hisar", None),
 ("Prof. Pradeep Kumar Dabla", "Department of Biochemistry, G.B. Pant Institute of Postgraduate Medical Education &amp; Research (GIPMER), Associated Maulana Azad Medical College, GNCTD, Delhi", None),
 ("Prof. Sandeep Saxena", "Computer Sc. &amp; Engg., IILM University, Greater Noida, Uttar Pradesh, India", None),
 ("Prof. Sonal Amit Jain", "PG Dept. of CS &amp; IT, Sardar Patel University, Gujarat", None),
 ("Prof. Sumeet Gill", "Computer Science, Department of Mathematics, Maharshi Dayanand University, Rohtak, Haryana", None),
 ("Radhey Shyam", "Director, Ministry of New &amp; Renewable Energy", None),
 ("Umesh Kumar Singh", "Professor, Institute of Computer Science, Vikram University, Ujjain", None),
 ("Vaibhav Ghandhi", "Director, FDU and Professor, Computer Science, Parul University", None),
]
board_page("national-advisory-board.html", "National Advisory Board", "Eminent academic leaders from across India advising ETRUST 2027.", NAB, "National Advisory Board")

TPC_RAW = """Vipin Kumar Gupta|Assistant Professor, Department of Electrical Engineering, Suresh Gyan Vihar University, Jaipur
Vinod Kumar|Assistant Professor, Lingaya's Vidyapeeth, Faridabad
Thanuja Kothakota|Assistant Professor, Computer Science and Engineering
Tanvi Chawla|Assistant Professor, Department of CSE, Manav Rachna International Institute of Research and Studies, Faridabad
Surya Kameswari Uduga|Assistant Professor, CSE, Acharya Nagarjuna University
Suniti Chouhan|Assistant Professor, Swami Keshvanand Institute of Technology, Management & Gramothan, Jaipur
Suhaib Ahmed|Senior Assistant Professor, Department of Electronics and Communication Engineering, Model Institute of Engineering and Technology, Jammu
Subhash Panwar|Professor, Govt. Engineering College Bikaner
Sonu Mittal|Professor, AIIT, Amity University, Noida
Somdatta Paul|Assistant Professor, Department of Electronics and Communication Engineering, Guru Nanak Institute of Technology
Saiyam Varshney|Assistant Professor, Department of Computer Science & Engineering, BSA College of Engineering & Technology, Mathura (UP)
Ruby Celsia Arul Selvaraj|Associate Professor, Food Technology, K. S. Rangasamy College of Technology
Raksithaa S.|Research Scholar, Department of Commerce, Christ University
Rakshit Kothari|Doctorate Scholar, College of Technology and Engineering, MPUAT, Udaipur, Rajasthan
Prof. (Dr.) Safia Farooqui|Professor / Director, Dr. D.Y. Patil Vidyapeeth Pune Centre for Online Learning
Prerna Ajmani|Assistant Professor, Vivekananda Institute of Professional Studies - TC
Pranjali Dilip Thakare|Professor, Pharmacology
Pooja Mishra|Assistant Professor, Computer Engineering, SPPU
Pankaj Kumar Vaishnav|Asst. Professor, Computer Science and Engineering, Geetanjali Institute of Technical Studies
Nilanjan Chakraborty|Assistant Professor, Amity Law School, Amity University Kolkata
Neha Tyagi|Assistant Professor-1, Amity University, Greater Noida
Navjot Singh Talwandi|Assistant Professor, Department of Computer Science and Engineering, Chandigarh University
Mr. Vinay Aseri|Assistant Professor, Naaraayan Shastri Institute of Technology - National Forensic Sciences University, MHA, Govt. of India
Mohit Tiwari|Assistant Professor, Department of Computer Science and Engineering, Bharati Vidyapeeth's College of Engineering, Delhi
Meenu Chopra|Associate Professor, Vivekananda Institute of Professional Studies - Technical Campus
Manka Sharma|Assistant Professor, Department of Computer Science and Engineering, School of Engineering and Sciences, GD Goenka University
Malini A.|Associate Professor, School of Computer Science and Engineering, Vellore Institute of Technology, Chennai Campus
Loveleen Kumar|Assistant Professor, Swami Keshvanand Institute of Technology, Management & Gramothan, Jaipur
Kumar Gauram|Research Scholar, ECE, IIT Roorkee
Kuldeep Singh Kaswan|Professor, Galgotias University, Greater Noida
Khushboo Jha|Computer Science & Engineering, Birla Institute of Technology Mesra, Jharkhand
Kajal Jain Mittal|Assistant Professor, Maharishi Markandeshwar Deemed to be University, Mullana
Jyothi Pillai|Professor, Information Technology, Bhilai Institute of Technology, Durg
Ipseeta Nanda|Vice Chairperson and Director, Rourkela Institute of Technology
Dr. Vishnu Kumar Aravamuthan|Associate Professor, Rajalakshmi Engineering College
Dr. Vinod Gill|Dept. of Mathematics, Govt. College Nalwa (Hisar), Haryana
Dr. Vijaya Choudhary|Assistant Professor, Computer Science and Engineering, IILM University, Greater Noida
Dr. Veena Yadav|Professor, Department of Computer Engineering
Dr. Vandana Sharma|Associate Professor, Christ University, Bengaluru
Dr. Surbhi Srivastava|Assistant Professor, School of Commerce, Finance and Accountancy, Christ University, Delhi NCR
Dr. Smriti Mathur|Master of Business Mgmt. Department, Christ (Deemed to be University)
Dr. Shubhi Gupta|Assistant Professor, Amity University
Dr. Shaik Khaja Mohiddin|Associate Professor, Siddhartha Academy of Higher Education, Deemed to be University
Dr. Shabnam|Assistant Professor, School of Computing, DIT University
Dr. Reema Ajmera|Professor, Department of Computer Science and Engineering, Global Institute of Technology Jaipur
Dr. Ramesh|Assistant Professor, Rajalakshmi Engineering College
Dr. Ram Kumar C|Professor (CSE) and Director, IQAC, Computer Science Department, Sri Krishna College of Technology, Kovaipudur, Coimbatore
Dr. Preeti Rana|Associate Professor, CGC University, Mohali
Dr. Mohebba Naaz|Associate Professor, ECE, Dean-Research and Development, Ravindra College of Engineering for Women
Dr. Mekala Ramasamy|Assistant Professor, School of Computing, SRM Institute of Technology
Dr. Manoj Kumar|Assistant Professor, Department of Mechanical Engineering, ABES Engineering College, Ghaziabad
Dr. Lokesh Jain|Associate Professor, Department of Computer Science and Engineering, Vivekananda Institute of Professional Studies - Technical Campus (VIPS-TC), Delhi
Dr. Gnanasankaran Natarajan|Assistant Professor, Department of Computer Science, Thiagarajar College, Madurai
Dr. Ekata Gupta|Associate Professor, Computer Science, Guru Nanak Institute of Management, affiliated to GGSIPU
Dr. Burhan U Din Abdullah|BDM, Shard University
Dr. Anwar Basha H|Associate Professor, Department of Computer Science and Engineering, Rajalakshmi Institute of Technology, Chennai, Tamil Nadu, India
Dr. Anup Lal Yadav|Associate Professor, CGC University, Mohali, Punjab
Dr. Ankur Chaudhary|Noida Institute of Engineering and Technology, Noida
Dr. Ajay Kumar|Assistant Professor, CSE, JECRC University, Jaipur
Dr. Abhishek Bajpai|Assistant Professor, Government Engineering College, Kannauj
Dr. Abha Pandey|Assistant Professor, Information Technology, JIMS, Vasant Kunj, New Delhi
Dr Pramoda Patro|Associate Professor, SR University, Warangal, Telangana, India
Dr Pasuluri Bindu Swetha|Professor, ECE Department, G Pullaiah College of Engineering and Technology
Dr Meena Tiwari|Associate Professor, CSE, Shri Ram Institute of Science & Technology, Jabalpur
Dr Kirti Shukla|Associate Professor, SCSE, IILM University, Greater Noida
Dr Dimple Chawla|Senior Assistant Professor, School of Information Technology, Vivekananda Institute of Professional Studies - Technical Campus
Dr Arvind Kumar|Associate Professor, MRIIRS
Dheeraj Kumar Dhaked|Assistant Professor, Veermata Jijabai Technological Institute, Mumbai
Dhanapal|Principal Engineer, Dell R&D
Devendran A|Associate Professor, Department of Data Science, SRIHER (DU)
Chirag I Patel|Associate Professor & HoD, CHARUSAT University
Chetna Sharma|Assistant Professor, Chitkara University, Punjab
Biswaranjan Acharya|Associate Professor, Marwadi University
Arvind Singh Rajpoot|Senior Research Scholar, Sardar Vallabhbhai National Institute of Technology, Surat, Gujarat
Anil Raza|Lecturer, Air University Pakistan
Amandeep Kaur|Professor, CSE, CUIET, Chitkara University, Punjab, India
Akoramurthy B|Senior Research Scholar, CSE, National Institute of Technology, Puducherry
Abhishek Gupta|Associate Professor, Swami Keshvanand Institute of Technology, Management and Gramothan, Jaipur
Aarti Sehwag|Assistant Professor, Department of Computer Science and Engineering, Bharati Vidyapeeth College of Engineering, New Delhi"""
TPC = [(n, html.escape(a), None) for n, a in (l.split("|") for l in TPC_RAW.strip().splitlines())]
board_page("technical-committee.html", "Technical Program Committee", "Reviewers and subject experts who ensure the academic quality of every ETRUST 2027 paper.", TPC, "Technical Program Committee")

# ------------------------------------------------------------------ KEYNOTE
SPEAKERS = [
 ("Dr. Jagdish Chand Bansal", "Department of Mathematics, South Asian University, New Delhi, India", "bansal.png", [
  "Dr. Jagdish Chand Bansal is an Associate Professor at South Asian University, New Delhi, and Visiting Faculty at Maths and Computer Science, Liverpool Hope University, UK. He obtained his Ph.D. in Mathematics from IIT Roorkee. His primary research interests include Swarm Intelligence and Nature-Inspired Optimization Techniques.",
  "Before joining South Asian University, he worked as an Assistant Professor at ABV-Indian Institute of Information Technology and Management, Gwalior, and BITS Pilani, India.",
  "He proposed the fission-fusion social structure-based optimization algorithm, Spider Monkey Optimization (SMO), which is being applied to various problems in the engineering domain.",
  "He has published more than 60 research papers in international journals and conferences. He has also received Gold Medals at both undergraduate and postgraduate levels.",
  "Apart from SADIC, he is the Series Editor of Algorithms for Intelligent Systems (AIS), published by Springer. He is also the Editor-in-Chief of the International Journal of Swarm Intelligence (IJSI), published by Inderscience.",
  "He serves as an Associate Editor of IEEE ACCESS (IEEE) and ARRAY (Elsevier). He is also a Steering Committee Member and General Chair of the annual SocProS conference series.",
  "He is the General Secretary of the Soft Computing Research Society (SCRS)."]),
 ("Dr. Sameer Rohadia", "Specialist Business Intelligence &amp; Data Warehouse, Hannover, Lower Saxony, Germany", "rohadia-speaker.png", [
  "Dr. Sameer Rohadia is a Business Intelligence and Data Warehouse specialist based in Hannover, Germany, currently associated with Hannover Re. He holds a Ph.D. in Management.",
  "With over 26 years of experience across technology, corporate training and academia, he leads Analytics Advisors, a corporate training and consulting initiative dedicated to empowering businesses and professionals through practical, industry-focused learning in Artificial Intelligence, Business Intelligence and Data Analytics.",
  "His key areas of expertise include Microsoft Power BI and Advanced Excel, Microsoft 365 Copilot, Generative AI and Business Analytics, Tableau and Data Visualization, and SQL and Data Analytics. He also supports organisations with BI consultancy projects using Power BI, Tableau and SQL.",
  "He is a Microsoft Certified Trainer (MCT) and holds certifications including Microsoft Certified: Azure Data Fundamentals, Analyzing &amp; Visualizing Data with Microsoft Power BI, Tableau Desktop Specialist, ITIL 4 Foundation, and Professional Scrum Master I &amp; II.",
  "His awards include the MTC Global Distinguished Teacher Award: Management (2018), the Innovation in Education Award 2016 from the Higher Education Forum (HEF) – Gujarat Chapter, the Award for Teaching Excellence from The Indus Foundation (2016), Best Professor in Information Technology at the National Education Awards 2015 by ABP News, and the Young Achiever Award at the World Education Congress Global Awards (2015)."]),
]
def speaker(name, aff, img, bio):
    more = (f'<details class="spk__bio"><summary>Read Full Profile</summary>{"".join(f"<p>{x}</p>" for x in bio)}</details>' if bio else "")
    return f'<article class="spk card reveal"><div class="spk__top"><div class="spk__photo"><img src="assets/img/people/{img}" alt="{esc(name)}" loading="lazy"></div><div class="spk__body"><span class="spk__tag">Keynote / Guest Speaker</span><h3>{name}</h3><p class="spk__aff">{aff}</p></div></div>{more}</article>'
spk_html = "".join(speaker(*x) for x in SPEAKERS)
page("keynote-speakers.html", f"Keynote / Guest Speakers | {CONF_SHORT}", "Keynote and guest speakers of ETRUST 2027.",
     f'''<section class="section"><div class="wrap"><div class="head head--center reveal"><span class="eyebrow">Speakers</span><h2>Keynote / Guest Speakers</h2></div>
<div class="spk-grid">{spk_html}</div>
<p class="reveal spk-more">More speakers will be announced soon.</p>
</div></section>''' + cta(),
     banner=("Keynote / Guest Speakers", "Voices shaping responsible and trustworthy AI.", ["Keynote / Guest Speakers"]))

# ------------------------------------------------------------------ INSTRUCTIONS FOR AUTHORS
MANU = ["Use title case for the paper title. Capitalise the first letter of each main word, except helping verbs and connecting words.",
 "Avoid using first-person words such as “I”, “we”, “us” and “our” in the manuscript.",
 "Carefully proofread the paper for grammar and English language usage before submission.",
 "Avoid abbreviations in the abstract.",
 "Use high-resolution figures. The recommended resolution is above 500 DPI. Do not include blurred images.",
 "Organise the paper clearly. It should include the title, objective, research gap, proposed methodology and results.",
 "At the end of the Introduction, explain the research motivation and briefly describe the organisation of the paper.",
 "Number all figures and tables and provide suitable captions.",
 "Do not insert tables as images or screenshots.",
 "Number all equations in sequence and explain them in the text.",
 "Refer to all figures, tables, equations and references in the main text. Check these citations before final submission.",
 "Include 5 to 8 keywords in the manuscript.",
 "Expand an abbreviation when it is first used. Avoid non-standard abbreviations.",
 "Number all sections and subsections. Do not use more than three levels of headings.",
 "If applicable, include the Acknowledgements section after the Conclusion.",
 "Keep author names and their order the same in the manuscript, submission portal and Consent to Publish form.",
 "Include each author’s name, affiliation and email address in the manuscript and on the submission portal. Also provide the corresponding author’s details.",
 "The Conclusion should present the main findings and, for experimental studies, include relevant statistical results.",
 "Ensure that all references are complete and that every listed reference is cited in the paper.",
 "Download the Springer Word or LaTeX template and prepare the manuscript according to the template. The standard page limit is 10 pages."]
manu = "".join(f"<li><i>{i+1:02d}</i><span>{t}</span></li>" for i, t in enumerate(MANU))

SECTIONS = [
 ("instructions", "Instructions for Authors", '<p class="lead">ETRUST – International Conference on Emerging Technologies and Responsible Trustworthy AI Systems invites original research papers related to the conference topics. Authors should clearly explain the background and context of their research.</p><p>Papers must be submitted by the announced submission deadline. After the deadline, new papers cannot be submitted, but details of papers already submitted may be edited.</p>'),
 ("submission", "Submission Guidelines", '<p>All papers must be submitted online through the ' + cmt('CMT submission link') + '. Papers should not be sent directly by email.</p><p>By submitting a paper, authors agree to follow the policies of ETRUST. The corresponding author must add the details of all co-authors to the ' + cmt('CMT portal') + ' so that all authors can receive important updates. During submission, the corresponding author must select at least one main topic related to the paper.</p><p>After submission, a unique Paper ID will be assigned. Authors should keep this ID and mention it in all future communication.</p><div class="grid g2" style="margin-top:18px"><div class="card"><h3>Article Types</h3><p>ETRUST welcomes papers presenting original and new research contributions related to its conference themes. Review and survey papers are not encouraged.</p></div><div class="card"><h3>Language</h3><p>Papers must be written in standard English.</p></div></div>'),
 ("manuscript", "Manuscript Preparation Guidelines", f'<p>Authors should follow these guidelines while preparing their manuscripts:</p><ul class="checklist">{manu}</ul>'),
 ("confidentiality", "Confidentiality", '<p>ETRUST follows a confidential review process. All information shared during peer review must be kept confidential. Misuse of confidential information is considered a serious professional violation and may be reported to the Conference Organisers. The Conference Organisers cannot be held responsible for any breach of confidentiality by reviewers.</p>'),
 ("review", "Review Process", '<p>By submitting a paper, authors agree to the single-blind peer-review process. Eligible papers will be reviewed by experts and checked for plagiarism using plagiarism-detection software, preferably Turnitin.</p><p>Authors must revise their papers according to the comments provided in the acceptance email. Further revisions may also be required before final publication, including after the conference.</p>'),
 ("plagiarism", "Plagiarism", '<p>ETRUST respects intellectual property rights and expects all authors to follow ethical research practices. Plagiarism means using another person’s words, ideas or work and presenting them as one’s own.</p><div class="kpis"><div class="kpi"><b>&gt;18%</b><span>Similarity index — paper will not be considered and may be rejected</span></div><div class="kpi"><b>≤2%</b><span>Maximum similarity from any single source</span></div><div class="kpi"><b>Turnitin</b><span>Preferred plagiarism-detection software</span></div></div>'),
 ("duplicate", "Duplicate or Concurrent Submissions", '<p>ETRUST aims to publish original research and avoid unnecessary duplication in the review process. A submitted paper must not have been published earlier or accepted for publication in a substantially similar form in another peer-reviewed venue.</p><p>The paper must not overlap substantially with any other paper submitted to another conference or journal at the same time. Any violation may lead to rejection and may be reported to the other publication venue.</p><p>If an author has another related paper under consideration at the same time, the author must cite it, explain clearly how the current paper is different, and include the related paper in the supplementary material. Authors may contact the Program Chairs if they need clarification.</p>'),
 ("attendance", "Attendance and Presentation", '<p>If a paper is accepted, at least one author must register for ETRUST and present the paper at the conference.</p><p>Acceptance does not guarantee final publication. Only papers that are presented at the conference will be forwarded to the publication partner. Presenting authors will receive a certificate of paper presentation.</p>'),
 ("publication", "Publication", '<p>All accepted and presented papers in the Academician, Industry and Student categories will be published in conference proceedings, subject to the policies of the publisher.</p><p><strong>Publisher:</strong> <span class="tba">TBA</span> &nbsp;·&nbsp; <strong>Indexing:</strong> <span class="tba">TBA</span></p><p>The publisher, indexing details and final publication venue are pending confirmation and will be announced here once finalised.</p><p>Papers accepted under the non-proceedings category will be published in peer-reviewed journals indexed in Google Scholar.</p>'),
 ("ethics", "Publication Ethics and Malpractice Statement", '''<p>ETRUST is committed to maintaining academic integrity, ethical research and responsible publication practices. In line with its focus on emerging technologies and responsible trustworthy AI systems, ETRUST promotes transparency, fairness, accountability and academic quality throughout the submission and publication process.</p>
<h3>Responsibilities of Authors</h3><p>Authors must submit original work that has not been published earlier and is not under consideration by another conference or journal. Papers must not contain plagiarism, self-plagiarism, fabricated data, falsified results or any other form of research misconduct. All sources must be properly cited.</p><p>All listed authors must have made a meaningful contribution to the research and must approve the final paper before submission. Authors must disclose any financial, institutional or personal conflict of interest that could affect the research. Submitting the same paper to more than one conference or journal at the same time is not allowed.</p>
<h3>Plagiarism Screening</h3><p>All submitted papers will be checked for similarity using plagiarism-detection software. Papers that exceed the acceptable similarity limit may be returned for revision or clarification. Confirmed plagiarism or unethical overlap may lead to rejection and notification to the authors’ institutions.</p>
<h3>Peer Review Process</h3><p>ETRUST follows a fair, careful and unbiased peer-review process. Each eligible paper will be evaluated by qualified reviewers based on originality, technical quality, relevance to the conference themes, clarity and contribution to responsible AI research.</p><p>Review decisions will be based on the academic quality of the paper, without discrimination.</p>
<h3>Responsibilities of Reviewers and Editorial Board</h3><p>Reviewers must provide objective, constructive and timely feedback. They must maintain confidentiality, disclose any conflict of interest and withdraw from reviewing when necessary.</p><p>The Editorial Board and Organising Committee are responsible for ensuring that the review process is fair, confidential and transparent. Publication decisions will be based on the quality of the research and its compliance with ethical standards.</p>
<h3>Ethical Compliance and Handling of Misconduct</h3><p>Research involving human participants, personal data or sensitive AI applications must follow applicable ethical standards and regulations. Authors must obtain the required approvals and mention them in the manuscript.</p><p>Any allegation of research misconduct will be investigated confidentially. If misconduct is confirmed, actions may include rejection of the paper, removal from the proceedings, notification to the authors’ institutions or restriction from future participation.</p>
<p><strong>ETRUST is committed to maintaining integrity, transparency and responsibility in research and publication, particularly in the development and application of artificial intelligence.</strong></p>'''),
]
toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in SECTIONS)
secs = "".join(f'<section id="{i}" class="prose"><h2>{t}</h2>{b}</section>' for i, t, b in SECTIONS)
page("instructions-for-authors.html", f"Instructions for Authors | {CONF_SHORT}", "Submission, manuscript preparation, review, plagiarism and publication ethics guidelines for ETRUST 2027.",
     f'<section class="section"><div class="wrap doc"><aside class="toc"><h4>On this page</h4><ol>{toc}</ol></aside><article>{secs}</article></div></section>' + cta("Ready to submit?", f"Prepare your manuscript using the Springer template and submit through the {cmt('CMT portal')}.", ("Submission Form", "submission.html"), ("Call for Papers", "call-for-papers.html")),
     banner=("Instructions for Authors", "Everything you need to prepare and submit a paper to ETRUST 2027.", ["Paper Submission", "Instructions for Authors"]))

# ------------------------------------------------------------------ CALL FOR PAPERS
cfp_tracks = ""
for i, (t, ic, items) in enumerate(TRACKS):
    lis = "".join(f"<li>{x}</li>" for x in items)
    wide = " track--wide" if len(items) > 4 else ""
    cfp_tracks += f'<article class="card track reveal{wide}"><div class="icon">{I[ic]}</div><div class="track__no">Track {i+1}</div><h3>{t}</h3><ul>{lis}</ul></article>'
cfp = f'''<section class="section"><div class="wrap">
<div class="head reveal"><span class="eyebrow">Conference Tracks</span><h2>Thematic Tracks</h2><p>ETRUST – International Conference on Emerging Technologies and Responsible Trustworthy AI Systems invites original research contributions in, but not limited to, the following thematic tracks:</p></div>
<div class="grid g2">{cfp_tracks}</div>
{note("<p><strong>Last but not the least:</strong> Original, unpublished research contributions addressing innovative ideas, emerging challenges, and interdisciplinary applications of intelligent computing and sustainable systems are also welcome, even if they do not fall directly under the above-mentioned tracks.</p>")}
</div></section>
<section class="section section--paper"><div class="wrap split split--top">
<div class="reveal prose"><span class="eyebrow">Quality Assurance</span><h2 style="font-family:var(--serif);font-size:40px;margin:12px 0 18px">Review Process</h2>
<ul class="checklist">
<li><i>01</i><span>All submitted papers will be reviewed by at least 2 independent reviewers. Additional reviewers will be consulted if required.</span></li>
<li><i>02</i><span>All papers will undergo a plagiarism check, and the similarity index must not exceed 10%.</span></li>
<li><i>03</i><span>The AI detection report must show 0% AI-generated content, and all images must be original or editable (no AI-generated tools allowed).</span></li>
<li><i>04</i><span>All papers must be formatted according to the Springer template.</span></li>
<li><i>05</i><span>Paper acceptance will be based on originality, significance, technical soundness, and clarity of presentation.</span></li>
<li><i>06</i><span>Authors must make sure that they submit previously unpublished papers to this conference.</span></li>
</ul></div>
<div class="reveal"><span class="eyebrow">Recognition</span><h2 style="font-family:var(--serif);font-size:40px;margin:12px 0 18px">Participation &amp; Awards</h2>
<div class="grid"><div class="card"><div class="icon">{I["doc"]}</div><h3>Presentation Certificate</h3><p>All accepted papers that are presented will be awarded a presentation certificate.</p></div>
<div class="card" style="background:var(--ink);border-color:var(--ink)"><div class="icon">{I["award"]}</div><h3 style="color:#fff">Best Paper Certificate</h3><p style="color:#d9d2bd">Awarded to the author(s) of the paper selected as the best submission, based on reviewers’ evaluations and the recommendations of the session chair.</p></div></div></div>
</div></section>{cta("Submit your research", f"Read the author instructions, then submit through the {cmt('CMT portal')}.", ("Instructions for Authors", "instructions-for-authors.html"), ("Important Dates", "important-dates.html"))}'''
page("call-for-papers.html", f"Call for Papers | {CONF_SHORT}", "Conference tracks, review process and awards for ETRUST 2027.", cfp,
     banner=("Call for Papers", "Original research on responsible, explainable, fair, safe and trustworthy AI.", ["Paper Submission", "Call for Papers"]))

# ------------------------------------------------------------------ IMPORTANT DATES
dl = "".join(f'<li class="reveal{" is-key" if d == "Conference Dates" else ""}"><span class="what">{d}</span><span class="when">{w}</span></li>' for i, (d, w) in enumerate(DATES))
page("important-dates.html", f"Important Dates | {CONF_SHORT}", "Key submission, notification and registration dates for ETRUST 2027.",
     f'<section class="section"><div class="wrap" style="max-width:860px"><div class="head head--center reveal"><span class="eyebrow">Timeline · 2–3 April 2027</span><h2>Important Events &amp; Dates</h2><p>Mark your calendar — every milestone on the road to ETRUST 2027.</p></div><ol class="dates">{dl}</ol>{note("<p>All deadlines are 11:59 PM Indian Standard Time (IST, UTC+05:30) on the date shown, unless stated otherwise.</p>")}</div></section>' + cta(),
     banner=("Important Dates", "Plan your submission and registration.", ["Paper Submission", "Important Dates"]))

# ------------------------------------------------------------------ SUBMISSION
sub_btn = (f'<a class="btn btn--gold" href="{CMT_LINK}" target="_blank" rel="noopener">Submit via CMT {I["arrow"]}</a>' if CMT_LINK
           else f'<a class="btn btn--gold" aria-disabled="true">CMT link opens soon</a>')
# Submission Form — text kept word-for-word from the reference page provided by the client.
SPR_GUIDE = "https://www.springer.com/gp/authors-editors/conference-proceedings/conference-proceedings-guidelines"
SPR_PPT = "https://assets.ctfassets.net/b4d0t67iwrjs/6JQ1lOOLTq8NFpsKLyPs0K/b59bee75880736845ffdca2ce00273c2/Proceedings_-_Author_guidelines__V8_20240304.pptx"
SPR_LATEX = "https://assets.ctfassets.net/b4d0t67iwrjs/6HjuuxMB8tryYfLtWhcT3a/715489d26bdf68def035a1e24f67e2d0/LaTex_Package.zip"
SPR_WORD = "https://assets.ctfassets.net/b4d0t67iwrjs/61D4gQKQaJuqyRIB8i5h8h/0e1b497360ae6c6d0e04fdf5d776a9e2/Word_Template.zip"
SPR_STEPS = "https://www.springernature.com/gp/authors/publish-a-book/step-by-step-conference-proceedings"
SPR_ACCESS = "https://www.springernature.com/gp/authors/publish-a-book/writing-your-manuscript/accessibility"
EXT = 'target="_blank" rel="noopener"'
cmt_line = f'<a href="{CMT_LINK}" {EXT}>{CMT_LINK}</a>' if CMT_LINK else 'link …..'
page("submission.html", f"Submission Form | {CONF_SHORT}", "Submission Form for ETRUST 2027.",
     f'''<section class="section"><div class="wrap"><article class="prose subform reveal">
<p>The authors are invited to submit the Full papers of the Research/Review Papers. The papers will be peer-reviewed and only the accepted and registered papers will be considered for presentation during the conference and publication in the proceedings.</p>
<h3 class="subform__note"><strong>NOTE:&nbsp;&nbsp;&nbsp;Acceptance of a full-length submission is strictly based on the reviewers’ comments.</strong></h3>
<p>All submissions need to be submitted through the CMT using the link:</p>
<p class="subform__cmt">{cmt_line}</p>
<p>Submission Form (Google Form): <a class="subform__cmt" href="{GOOGLE_FORM}" {EXT}>{GOOGLE_FORM}</a></p>
<p>At least one of the authors of an accepted paper needs to register for the conference and to present the paper(s) through an offline mode presentation.</p>
<p>All manuscripts should be prepared in the following Springer’s Book Chapter template.</p>
<p><strong>Precaution:</strong>&nbsp;The authors are advised to take care of the technical language used in the manuscript and refrain from using words that are prohibited at the national and international levels.</p>
<h2>Guidelines for conference paper authors</h2>
<ul>
<li>Author guidelines&nbsp;<a href="{SPR_PPT}" {EXT}>(download)</a>&nbsp;and templates to prepare the final manuscript&nbsp;<a href="{SPR_GUIDE}" {EXT}>(link</a>, download&nbsp;<a href="{SPR_LATEX}" {EXT}>LaTex Package</a>/<a href="{SPR_WORD}" {EXT}>Word Template</a></li>
<li>Information on third party material e.g. images taken from other sources, the web, etc.&nbsp;<a href="{SPR_STEPS}" {EXT}>(link)</a></li>
<li>Code of Conduct for Authors&nbsp;<a href="{SPR_STEPS}" {EXT}>(link)</a></li>
<li>Springer Nature Book Publishing Policies, which also covers Atlantis Press&nbsp;<a href="{SPR_STEPS}" {EXT}>(link)</a></li>
<li>Atlantis Press, as part of Springer Nature, is committed to making our content as accessible as possible to everyone, including those with visual, hearing, cognitive and motor impairments. We’re constantly improving the accessibility of our website and digital content to ensure we provide equal access for all our users. see the&nbsp;<a href="{SPR_ACCESS}" {EXT}>(Accessibility for book authors)</a></li>
</ul>
<p>Note: The Microsoft CMT service was used for managing the peer-reviewing process for this conference. This service was provided for free by Microsoft, and they bore all expenses, including costs for Azure cloud services as well as for software development and support.</p>
</article></div></section>''',
     banner=("Submission Form", "", ["Paper Submission", "Submission Form"]))

# ------------------------------------------------------------------ REGISTRATION
FEES = [("Students UG &amp; PG", "₹1,500", "USD 30", "₹2,000", "USD 35"),
        ("Research Scholars", "₹2,500", "USD 100", "₹3,000", "USD 105"),
        ("Academicians", "₹3,000", "USD 125", "₹3,500", "USD 130"),
        ("Corporate / Industry Professionals", "₹3,500", "USD 150", "₹4,000", "USD 155"),
        ("Attendees", "₹1,000", "USD 50", "₹1,500", "USD 55")]
rows = "".join(f'<tr><td>{i+1}</td><td class="cat">{c}</td><td class="fee" data-l="Online · Indian">{a}</td><td class="fee" data-l="Online · Foreign">{b}</td><td class="fee" data-l="Offline · Indian">{d}</td><td class="fee" data-l="Offline · Foreign">{e}</td></tr>' for i, (c, a, b, d, e) in enumerate(FEES))
form_btn = (f'<a class="btn btn--gold" href="{GOOGLE_FORM}" target="_blank" rel="noopener">Fill the Google Form {I["arrow"]}</a>' if GOOGLE_FORM
            else '<a class="btn btn--gold" aria-disabled="true">Google Form link coming soon</a>')
IMP = [
 ("Online Registration", "The registration fee for online participants includes virtual paper presentation, an e-certificate of participation/presentation, and an e-souvenir."),
 ("Offline Registration", "The registration fee for offline participants includes physical paper presentation, a hard copy of the presentation certificate, e-souvenir, registration kit, high tea, and lunch on Day 1."),
 ("Venue for Offline Participants", "Offline participants are required to attend the conference physically at GRD Uttarakhand University, Dehradun."),
 ("Online Participation", "Participants opting for online registration will be allowed to attend and present their papers virtually through the designated online platform. The joining details will be shared with registered participants."),
 ("Certificate Issuance", "The paper presentation certificate will be issued only to the registered author who actually presents the paper."),
 ("Co-Author Registration", "If co-authors also require individual presentation/participation certificates, each co-author must register separately by paying the applicable registration fee."),
 ("Registration Deadline", "Authors and participants are requested to complete the registration process and fee payment within the stipulated deadline."),
 ("Registration Confirmation", "Registration will be considered confirmed only after successful payment and submission of the registration details/proof of payment."),
 ("Paper Presentation", "Registered authors must present their accepted papers in the respective technical sessions as per the conference schedule."),
 ("Presentation Format", "Authors are requested to prepare their presentations in PowerPoint or PDF format and follow the presentation time allotted by the session chair."),
 ("Author Details", "Authors must ensure that their names, affiliations, email addresses, and paper details are correctly provided in the registration form."),
 ("Communication", "All important updates regarding the conference schedule, presentation slots, online meeting links, and other arrangements will be communicated through the registered email address."),
 ("Multiple Accepted Papers", "If an author has more than one accepted paper, each paper must be registered separately, with a separate registration fee for each paper."),
 ("Non-Refundable Registration Fee", "The registration fee is non-refundable once the camera-ready paper has been submitted and the online registration process has been completed."),
 ("Mandatory Google Form Submission", "All authors must fill out the Google Form after completing the registration process. Submission of the Google Form is mandatory to complete the registration for ETRUST 2027."),
]
imp_html = "".join(f'<li class="rn reveal"><span class="rn__no">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(IMP))
reg = f'''<section class="section"><div class="wrap">
<div class="head reveal"><span class="eyebrow">Fee Structure</span><h2>Registration Fee Structure — Presentation</h2><p>Online &amp; Offline Participation</p></div>
<div class="table-wrap reveal"><table>
<thead><tr class="grp"><th rowspan="2" style="text-align:left;vertical-align:bottom;color:#fff">S. No.</th><th rowspan="2" style="text-align:left;vertical-align:bottom;color:#fff">Category</th><th colspan="2">Online Participation</th><th colspan="2">Offline Participation</th></tr>
<tr><th>Indian</th><th>Foreign</th><th>Indian</th><th>Foreign</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<div class="concession reveal"><div class="concession__head">{I["info"]}<div><span class="eyebrow">Note</span><h3>IIRF Membership Concession</h3></div></div>
<p>Registered members of the International Innovation and Research Foundation (IIRF) will be eligible for a concession on the applicable registration fee as follows:</p>
<div class="concession__grid"><div><span>Offline Registration</span><b>INR 500 / USD 5</b></div><div><span>Online Registration</span><b>INR 300 / USD 3</b></div></div>
<p class="concession__foot">This concession applies exclusively to duly registered IIRF members across all registration categories.</p></div>
<div class="card reveal" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;margin-top:24px"><div><h3 style="margin:0">Registration Fee Structure — Publication</h3><p>Publication fee details will be announced soon.</p></div><span class="tba">TBA</span></div>
</div></section>
<section class="section section--paper"><div class="wrap">
<div class="head reveal"><span class="eyebrow">Please Note</span><h2>Important Notes</h2></div>
<ol class="reg-notes">{imp_html}</ol>
{note("<p>Accepted and presented papers will be published in any one of our publication partners — <strong>TBA</strong> — based on Editorial Committee recommendation and publisher approval. Papers accepted under the non-proceeding categories will be published in peer-reviewed, Google Scholar-indexed journals.</p>")}
</div></section>
<section class="section"><div class="wrap">
<div class="head reveal"><span class="eyebrow">Payment</span><h2>Payment Instructions</h2></div>
<div class="grid g3 pay-grid">
<div class="card reveal"><div class="icon">{I["scale"]}</div><h3>For Indian Delegates</h3><p>Payment can be made through NEFT/RTGS. Details will be provided soon. Please check back for updates.</p></div>
<div class="card reveal"><div class="icon">{I["globe"]}</div><h3>For Foreign Delegates</h3><p>Payment can be made through SWIFT/Wire transfer. Details will be provided soon. Please check back for updates.</p></div>
<div class="card reveal"><div class="icon">{I["doc"]}</div><h3>Payment through Bank</h3><p>Bank account details for payment will be provided soon.</p><span class="tba" style="margin-top:14px">TBA</span></div>
</div>
<div class="form-cta pay-cta reveal"><div><h3>Pay Online</h3><p>Pay the registration fee online through Razorpay.</p></div><a class="btn btn--gold" href="{PAY_LINK}" target="_blank" rel="noopener">Pay Now {I["arrow"]}</a></div>
<div class="form-cta reveal"><div><h3>Mandatory: Complete the Google Form</h3><p>Please complete the Google Form after making the registration payment. Filling out the form is mandatory to complete the registration process for ETRUST 2027.</p></div>{form_btn}</div>
</div></section>'''
page("registration.html", f"Registration | {CONF_SHORT}", "Registration fees, notes and payment instructions for ETRUST 2027.", reg,
     banner=("Registration", "Fee structure, inclusions and payment instructions.", ["Paper Submission", "Registration"]))

# ------------------------------------------------------------------ PUBLICATION
page("publication.html", f"Publication | {CONF_SHORT}", "Publication and proceedings of ETRUST 2027.",
     announce("Publication — Proceedings", "Publisher: TBA · Indexing: TBA · Publication venue: TBA. The publisher, indexing details and final conference or journal venue are pending confirmation and will be updated here once officially decided. Accepted and presented papers will be published based on Editorial Committee recommendation and publisher approval. Papers accepted under the non-proceeding categories will be published in peer-reviewed, Google Scholar indexed journals.", "doc") + cta(),
     banner=("Publication", "Proceedings and journal publication opportunities.", ["Paper Submission", "Publication"]))

# ------------------------------------------------------------------ SPONSORS
spons = f'''<section class="section"><div class="wrap">
<div class="head head--center reveal"><span class="eyebrow">Partner With Us</span><h2>Call for Sponsors</h2><p>Partner with ETRUST 2027 to connect with researchers, academicians and industry professionals working on responsible and trustworthy AI.</p></div>
<div class="grid g2">
<div class="announce reveal" style="padding:48px 30px"><div class="seal-mini">{I["handshake"]}</div><span class="tba">TBA</span><h2 style="margin-top:14px;font-size:32px">Academic Partners</h2><p>Academic partners will be announced soon.</p></div>
<div class="announce reveal" style="padding:48px 30px"><div class="seal-mini">{I["award"]}</div><span class="tba">TBA</span><h2 style="margin-top:14px;font-size:32px">Govt. &amp; Private Sponsors</h2><p>Government and private sponsors will be announced soon.</p></div>
</div></div></section>{cta("Interested in sponsoring?", f"Write to us at {EMAIL} and our team will share the sponsorship details.", ("Contact Us", "contact.html"), ("Email the Team", "mailto:" + EMAIL))}'''
page("sponsors.html", f"Call for Sponsors | {CONF_SHORT}", "Sponsorship and academic partnership opportunities at ETRUST 2027.", spons,
     banner=("Call for Sponsors", "Academic, government and private partnership opportunities.", ["Call for Sponsors"]))

# ------------------------------------------------------------------ VENUE
PLACES = [
 ("fri.jpg", "Forest Research Institute", "Dehradun", "A landmark of Dehradun, famous for its grand colonial-era architecture set amid sprawling green lawns.", "Forest Research Institute campus, Dehradun — Wikimedia Commons"),
 ("rishikesh.jpg", "Rishikesh", "Approx. 45 km", "The ‘Yoga Capital of the World’ on the banks of the Ganga, known for its iconic suspension bridges and ashrams.", "Laxman Jhula, Rishikesh — Wikimedia Commons"),
 ("haridwar.jpg", "Haridwar", "Approx. 55 km", "One of India’s oldest living cities, renowned for the evening Ganga Aarti at Har Ki Pauri.", "Har Ki Pauri, Haridwar — Wikimedia Commons"),
 ("kedarnath.jpg", "Kedarnath", "Garhwal Himalaya", "A revered Himalayan temple town set against snow-clad peaks, part of the Char Dham pilgrimage.", "Kedarnath Temple — Wikimedia Commons"),
 ("valley.jpg", "Valley of Flowers", "UNESCO World Heritage Site", "A high-altitude Himalayan valley celebrated for its meadows of alpine flowers.", "Valley of Flowers National Park — Wikimedia Commons"),
 ("grd-outdoor.webp", "GRD Campus Life", "214, Rajpur Road", "A green, vibrant campus on Rajpur Road — the gateway road from Dehradun towards Mussoorie, the ‘Queen of the Hills’.", "GRD Uttarakhand University"),
]
pl = "".join(f'<article class="place reveal"><figure><img src="assets/img/campus/{f}" alt="{t}" loading="lazy"></figure><div><span class="km">{k}</span><h3>{t}</h3><p>{d}</p></div></article>' for f, t, k, d, _ in PLACES)
venue = f'''<section class="section"><div class="wrap"><figure class="campus-hero reveal"><img src="assets/img/campus/grd-campus.jpg" alt="GRD Uttarakhand University campus, Dehradun"><figcaption><span class="eyebrow">The Venue</span><strong>GRD Uttarakhand University</strong><span>214, Rajpur Road · Dehradun · Uttarakhand</span></figcaption></figure></div><div class="wrap split">
<div class="reveal"><span class="eyebrow">Conference Venue</span><h2 style="font-family:var(--serif);font-size:clamp(30px,3.4vw,46px);margin:12px 0 18px">GRD Uttarakhand University</h2>
<p class="lead">The conference will be held at GRD Uttarakhand University, Dehradun — in the scenic Doon Valley at the foothills of the Himalayas.</p>
<div class="card" style="margin:22px 0"><ul class="addr" style="list-style:none;margin:0;padding:0;display:grid;gap:14px">
<li style="display:flex;gap:12px">{I["pin"].replace("<svg", "<svg width=20 height=20 style='flex:none;color:var(--gold)'")}<span><strong>Venue</strong><br>{ADDRESS}</span></li>
<li style="display:flex;gap:12px">{I["phone"].replace("<svg", "<svg width=20 height=20 style='flex:none;color:var(--gold)'")}<a href="tel:18002701140" style="text-decoration:none">{GRD_PHONE}</a></li>
<li style="display:flex;gap:12px">{I["mail"].replace("<svg", "<svg width=20 height=20 style='flex:none;color:var(--gold)'")}<a href="mailto:{EMAIL}" style="text-decoration:none">{EMAIL}</a></li>
<li style="display:flex;gap:12px">{I["mail"].replace("<svg", "<svg width=20 height=20 style='flex:none;color:var(--gold)'")}<a href="mailto:{IIRF_EMAIL}" style="text-decoration:none">{IIRF_EMAIL}</a></li></ul></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn--gold" href="{MAP_DIR}" target="_blank" rel="noopener">Get Directions {I["arrow"]}</a><a class="btn btn--line" href="transportation.html">How to Reach</a></div></div>
<div class="map reveal"><iframe title="Map of GRD Uttarakhand University" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
<section class="section section--paper"><div class="wrap">
<div class="head head--center reveal"><span class="eyebrow">Discover</span><h2>Highlights of Uttarakhand</h2><p>Known as <em>Devbhoomi</em> — the Land of the Gods — Uttarakhand offers Himalayan landscapes, spiritual towns and rich natural heritage close to Dehradun.</p></div>
<div class="grid g3">{pl}</div>
<div style="text-align:center;margin-top:34px" class="reveal"><a class="btn btn--dark" href="explore-dehradun.html">Explore the Dehradun Guide {I["arrow"]}</a></div>
<p class="credit">Photos: Wikimedia Commons (Forest Research Institute, Rishikesh, Haridwar, Kedarnath, Valley of Flowers) and GRD Uttarakhand University.</p>
</div></section>'''
page("venue.html", f"Conference Venue | {CONF_SHORT}", "ETRUST 2027 venue — GRD Uttarakhand University, Dehradun, and highlights of Uttarakhand.", venue,
     banner=("Conference Venue", "GRD Uttarakhand University · Dehradun · Uttarakhand", ["Venue", "Conference Venue"]))

# ------------------------------------------------------------------ TRANSPORTATION
TRANS = [("plane", "By Air", "Jolly Grant Airport (DED), Dehradun", "The nearest airport, with regular domestic flights from Delhi, Mumbai, Bengaluru and other major cities. The campus is approximately 30 km away by road (about 50–60 minutes). International delegates can connect via Indira Gandhi International Airport, New Delhi."),
         ("train", "By Rail", "Dehradun Railway Station (DDN)", "Well connected to New Delhi and other major cities, including Shatabdi and Vande Bharat express services. The campus on Rajpur Road is approximately 6 km from the station."),
         ("bus", "By Road", "ISBT Dehradun", "Dehradun is about 250 km from New Delhi via the national highway, with frequent Volvo and state transport buses from Delhi ISBT Kashmere Gate. ISBT Dehradun is approximately 10 km from the campus."),
         ("car", "Local Travel", "Taxis, app-cabs &amp; auto-rickshaws", "App-based cabs, prepaid taxis and auto-rickshaws are readily available from the airport, railway station and bus terminal to Rajpur Road.")]
tr = "".join(f'<article class="card reveal"><div class="icon">{I[ic]}</div><div class="track__no">{a}</div><h3>{b}</h3><p>{c}</p></article>' for ic, a, b, c in TRANS)
page("transportation.html", f"Transportation | {CONF_SHORT}", "How to reach GRD Uttarakhand University, Dehradun for ETRUST 2027.",
     f'<section class="section"><div class="wrap"><div class="head head--center reveal"><span class="eyebrow">How to Reach</span><h2>Getting to Dehradun</h2><p>GRD Uttarakhand University, {ADDRESS}</p></div><div class="grid g2">{tr}</div>{note("<p>Distances and travel times are approximate. Please plan your travel in advance, especially in March, and contact the organising team for any assistance.</p>")}<div class="map reveal" style="margin-top:28px"><iframe title="Map of GRD Uttarakhand University" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>',
     banner=("Transportation", "Reaching the venue by air, rail and road.", ["Venue", "Transportation"]))

# ------------------------------------------------------------------ VISA
visa = f'''<section class="section"><div class="wrap split split--top">
<div class="reveal prose"><span class="eyebrow">International Delegates</span><h2 style="font-family:var(--serif);font-size:40px;margin:12px 0 18px">Visa Information</h2>
<p>For visa information, please visit <a href="https://www.mha.gov.in/" target="_blank" rel="noopener">Visitor Supporting Documents, Ministry of Home Affairs, Government of India</a>. Please email <a href="mailto:{EMAIL}">{EMAIL}</a> to request a visa invitation letter so that you can print and use it in obtaining a visa.</p>
<p>Obtaining a Visa Support Letter from the ETRUST 2027 Conference will not guarantee that your India visa application will be approved. The letter is merely supplementary information that explains a visa applicant’s intended purpose of travel to India.</p></div>
<div class="reveal"><div class="card"><div class="icon">{I["shield"]}</div><h3>Visa Support Letter Policy</h3><p style="margin-bottom:14px">For security purposes, the conference has a policy for issuing official Visa Support Letters as follows:</p>
<ul class="checklist"><li><i>01</i><span>Visa Support Letters will be issued only after you have successfully registered and paid for your conference.</span></li>
<li><i>02</i><span>Visa Support Letters can only be issued for the person registered to attend the conference in the form of a participant, author, chair, or speaker.</span></li>
<li><i>03</i><span>Unfortunately, we cannot issue Visa Support Letters for guests of participants.</span></li></ul></div></div>
</div></section>'''
page("visa.html", f"Visa | {CONF_SHORT}", "Visa information and visa support letter policy for ETRUST 2027 international delegates.", visa,
     banner=("Visa", "Information for international delegates travelling to India.", ["Venue", "Visa"]))

# ------------------------------------------------------------------ CONTACT
contact = f"""<section class="section"><div class="wrap">
<div class="head head--center reveal"><span class="eyebrow">Get in Touch</span><h2>We’re Here to Help</h2><p>Thank you for your interest in ETRUST 2027. For any query regarding paper submission, registration, publication, sponsorship, travel or visa support, simply write to us — our team usually responds within 48 hours.</p></div>
<div class="mail-hero reveal">
  <div class="mail-hero__ic">{I["mail"]}</div>
  <span class="mail-hero__lbl">Official Conference Email</span>
  <a class="mail-hero__addr" href="mailto:{EMAIL}">{EMAIL}</a>
  <p>Please mention your Paper ID (if any) in the subject line for a faster response.</p>
  <a class="btn btn--gold" href="mailto:{EMAIL}?subject=%5BETRUST%202027%5D%20Query">Write to Us {I["arrow"]}</a>
</div>
<div class="grid g3 contact-people">
  <article class="card reveal coord">
    <div class="avatar"><img src="assets/img/people/monika.jpg" alt="Dr. Monika Tyagi" loading="lazy"></div>
    <span class="role">Conference Coordinator</span>
    <h3>Dr. Monika Tyagi</h3>
    <p>Organizing Secretary, ETRUST 2027</p>
    <a class="coord__link" href="tel:+919457031042">{I["phone"]}<span>{MONICA_PHONE}</span></a>
    <a class="coord__link" href="mailto:{EMAIL}">{I["mail"]}<span>{EMAIL}</span></a>
  </article>
  <article class="card reveal coord">
    <div class="avatar"><img src="assets/img/people/nitish.webp" alt="Nitish Mathath" loading="lazy"></div>
    <span class="role">Organizing Secretary · IIRF</span>
    <h3>Mr. Nitish Mathath</h3>
    <p>International Innovation and Research Foundation</p>
    <a class="coord__link" href="tel:+918290560143">{I["phone"]}<span>{NITISH_PHONE_2}</span></a>
    <a class="coord__link" href="tel:+919571199975">{I["phone"]}<span>{PHONE}</span></a>
    <a class="coord__link" href="mailto:{IIRF_EMAIL}">{I["mail"]}<span>{IIRF_EMAIL}</span></a>
  </article>
  <article class="card reveal coord">
    <div class="avatar"><span class="ini ini--icon" aria-hidden="true">{I["pin"]}</span></div>
    <span class="role">Conference Venue</span>
    <h3>GRD Uttarakhand University</h3>
    <p>{ADDRESS}</p>
    <a class="coord__link" href="tel:18002701140">{I["phone"]}<span>{GRD_PHONE}</span></a>
    <a class="coord__link" href="{MAP_DIR}" target="_blank" rel="noopener">{I["arrow"]}<span>Get Directions</span></a>
  </article>
</div>
</div></section>
<section class="section--tight section" style="padding-top:0"><div class="wrap"><div class="map reveal"><iframe title="Map of GRD Uttarakhand University" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>"""
page("contact.html", f"Contact Us | {CONF_SHORT}", "Contact the ETRUST 2027 organising team at conference@grdedu.in.", contact,
     banner=("Contact Us", "One email away — we usually respond within 48 hours.", ["Contact Us"]))

# ------------------------------------------------------------------ EXPLORE DEHRADUN
DOON = [
 ("robbers-cave.jpg", "Robber’s Cave (Gucchupani)", "Nature · Adventure", "Approx. 8 km", "A dramatic river cave where a stream flows through a narrow limestone gorge — wade through ankle-deep water between towering rock walls. Carry a spare pair of shoes.", "1–2 hours"),
 ("fri.jpg", "Forest Research Institute", "Heritage · Architecture", "Approx. 9 km", "A magnificent Greco-Roman and colonial-style campus set within 450 hectares of greenery, with six fascinating museums on forestry and natural history.", "2–3 hours"),
 ("mindrolling.jpg", "Mindrolling Monastery", "Spiritual · Culture", "Approx. 14 km", "One of India’s largest Tibetan Buddhist centres, home to the Great Stupa — an iconic golden-crowned structure surrounded by serene gardens.", "1–2 hours"),
 ("sahastradhara.jpg", "Sahastradhara", "Nature · Wellness", "Approx. 14 km", "The ‘thousand-fold spring’ — sulphur-rich waters, limestone caves and terraced pools in a quiet valley, with a ropeway offering sweeping views.", "Half day"),
 ("clock-tower.jpg", "Clock Tower &amp; Paltan Bazaar", "Shopping · Food", "Approx. 6 km", "The heart of the city. Browse woollens, basmati rice, local handicrafts and bakery treats, and sample Garhwali street food in the bustling lanes.", "2–3 hours"),
 ("mussoorie.jpg", "Mussoorie &amp; Mall Road", "Hill Station", "Approx. 30 km", "The ‘Queen of the Hills’. Stroll along Mall Road, ride the cable car to Gun Hill and enjoy panoramic Himalayan views — just an hour’s drive up the same Rajpur Road.", "Full day"),
 ("kempty.jpg", "Kempty Falls", "Nature · Scenic", "Approx. 45 km", "A beautiful cascade in the hills beyond Mussoorie, ideal to combine with a Mussoorie day trip.", "Add-on to Mussoorie"),
 ("rajaji.jpg", "Rajaji National Park", "Wildlife · Safari", "Approx. 30 km", "A vast tiger reserve along the Shivaliks, known for elephants, spotted deer and over 300 bird species. Jeep safaris are available from multiple gates.", "Half day"),
]
NEAR = [
 ("Malsi Deer Park", "A green zoological park on Mussoorie Road — very close to the campus and perfect for a relaxed evening walk."),
 ("Tapkeshwar Mahadev Temple", "An ancient cave temple of Lord Shiva, where water drips naturally over the Shivling."),
 ("Shikhar Falls", "A short forest trek near Rajpur leading to a tranquil waterfall — a favourite with locals."),
 ("Buddha Temple (Clement Town)", "Part of the Mindrolling complex, famed for its murals and peaceful gardens."),
 ("Lachhiwala Nature Park", "Shaded picnic spot with man-made pools along the Haridwar Road."),
 ("Rishikesh &amp; Haridwar", "The spiritual twin cities on the Ganga — the evening Ganga Aarti is an unforgettable experience."),
]
FOOD = [("Garhwali Thali", "Kafuli, phaanu, chainsoo, mandua roti and jhangora kheer."),
        ("Bakery Classics", "Dehradun’s legendary rusks, buns and cream rolls."),
        ("Momos &amp; Thukpa", "A Tibetan legacy, best enjoyed around Paltan Bazaar and Rajpur Road."),
        ("Basmati &amp; Litchis", "The Doon Valley’s famed produce — take some home.")]
cards = "".join(f"""<article class="guide reveal"><figure><img src="assets/img/doon/{f}" alt="{t}" loading="lazy"><span class="guide__tag">{tag}</span></figure><div class="guide__body"><div class="guide__meta"><span>{I["pin"]}{km}</span><span>{I["cal"]}{dur}</span></div><h3>{t}</h3><p>{d}</p></div></article>""" for f, t, tag, km, d, dur in DOON)
near = "".join(f'<li class="reveal"><b>{a}</b><span>{b}</span></li>' for a, b in NEAR)
food = "".join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in FOOD)
itin = [("Half Day", "City Classics", "Forest Research Institute → Clock Tower &amp; Paltan Bazaar → dinner on Rajpur Road."),
        ("One Day", "Caves &amp; Monasteries", "Robber’s Cave → Sahastradhara → Mindrolling Monastery at sunset."),
        ("Two Days", "Into the Hills", "Day 1: Mussoorie, Mall Road &amp; Gun Hill. Day 2: Kempty Falls or a Rajaji safari.")]
it = "".join(f'<div class="card reveal itin"><span class="track__no">{a}</span><h3>{b}</h3><p>{c}</p></div>' for a, b, c in itin)
explore = f"""<section class="section"><div class="wrap">
<div class="head head--center reveal"><span class="eyebrow">A Visitor’s Guide</span><h2>Things to See in Dehradun</h2><p>Coming for ETRUST 2027? Make the most of your trip. Here are the experiences our team recommends — distances are approximate, from the GRD campus on Rajpur Road.</p></div>
<div class="tips reveal">
  <div><b>Weather in April</b><span>Pleasant · approx. 15–32 °C</span></div>
  <div><b>Getting Around</b><span>App cabs, taxis &amp; autos</span></div>
  <div><b>Best For</b><span>Nature, heritage &amp; food</span></div>
  <div><b>Pack</b><span>Light layers &amp; walking shoes</span></div>
</div>
<div class="grid g4 guides">{cards}</div>
<p class="credit">Photos: Wikimedia Commons contributors.</p>
</div></section>
<section class="section section--paper"><div class="wrap">
<div class="head head--center reveal"><span class="eyebrow">Plan Your Time</span><h2>Suggested Itineraries</h2><p>Whether you have an afternoon or a weekend, Dehradun rewards every traveller.</p></div>
<div class="grid g3">{it}</div>
</div></section>
<section class="section"><div class="wrap split split--top">
<div class="reveal"><span class="eyebrow">Hidden Gems</span><h2 class="h-serif">Also Worth a Visit</h2><ul class="near">{near}</ul></div>
<div class="reveal"><span class="eyebrow">Taste of the Doon</span><h2 class="h-serif">What to Eat &amp; Take Home</h2><div class="grid g2">{food}</div>
{note("<p>Planning a trip around the conference? Write to <a href='mailto:" + EMAIL + "'>" + EMAIL + "</a> and our team will be glad to share local guidance.</p>", True)}</div>
</div></section>{cta("See you in Dehradun", "Join us on 2–3 April 2027 at GRD Uttarakhand University.", ("Register Now", "registration.html"), ("How to Reach", "transportation.html"))}"""
page("explore-dehradun.html", f"Explore Dehradun | {CONF_SHORT}", "A visitor’s guide to Dehradun for ETRUST 2027 delegates — places to see, itineraries and local food.", explore,
     banner=("Explore Dehradun", "A delegate’s guide to the Doon Valley — hills, heritage, monasteries and more.", ["Venue", "Explore Dehradun"]))
