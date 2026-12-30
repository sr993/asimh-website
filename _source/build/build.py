#!/usr/bin/env python3
"""Stamps shared header/footer into each ASIMH page."""
import pathlib, sys
OUT = pathlib.Path(sys.argv[1])
PAGES = pathlib.Path(__file__).parent / "pages"

ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.5 2.5C19.5 15.4 12 20 12 20z"/></svg>',
}
MARK = '''<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="oklch(34% .07 155)"/><g fill="oklch(85% .16 90)"><ellipse cx="20" cy="12.5" rx="4.2" ry="6"/><ellipse cx="20" cy="27.5" rx="4.2" ry="6"/><ellipse cx="12.5" cy="20" rx="6" ry="4.2"/><ellipse cx="27.5" cy="20" rx="6" ry="4.2"/></g><circle cx="20" cy="20" r="3.2" fill="oklch(34% .07 155)"/></svg>'''

NAV = [("index.html","Home"),("about.html","About"),("our-story.html","Our story"),("outreach.html","Outreach"),("events.html","Events"),("journal.html","Journal"),("get-involved.html","Get involved")]
PHONE_HREF = "tel:+919007056666"; PHONE = "+91 90070 56666"; EMAIL = "asimh0023@gmail.com"
ADDR = "Teghari Village, Madanpur, Nadia, West Bengal, India"

def header(cur):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Amal Som Institute of Mental Health, home">{MARK}<div><b>ASIMH</b><span>Amal Som Institute of Mental Health</span></div></a>
  <nav class="nav" id="nav" aria-label="Main">{links}</nav>
  <a class="btn btn--primary" href="get-involved.html#help">Get help</a>
  <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Open menu">{ICON["menu"]}</button>
</div></header>'''

def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="foot"><div class="wrap">
  <div class="grid">
    <div class="c-5"><h2>Care that stays close to home.</h2><p class="small" style="margin-top:16px;max-width:40ch">An autonomous, community-based mental health institute on the Manas campus in Nadia, West Bengal.</p></div>
    <div class="c-4"><h3>Reach us</h3><ul class="contact">
      <li>{ICON["phone"]}<a href="{PHONE_HREF}">{PHONE}</a></li>
      <li>{ICON["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{ICON["pin"]}<span>{ADDR}</span></li></ul></div>
    <div class="c-3"><h3>Pages</h3><ul>{links}<li><a href="https://www.mentalhealthmanas.com">MANAS society</a></li></ul></div>
  </div>
  <div class="foot-base"><span>© <span id="year">2026</span> Amal Som Institute of Mental Health (ASIMH)</span><span>Teghari Village, Madanpur, Nadia, West Bengal</span></div>
</div></footer>'''

def page(fname, title, desc, body, cur=None):
    cur = cur or fname
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Website for the Amal Som Institute of Mental Health (ASIMH), a community mental health institute in rural West Bengal. Visitors read about its care, training, awareness and research work, its history, outreach and journal, and find ways to get help, volunteer or donate. Photographic, calm layout in leaf green, white and mustard yellow. A nonprofit or NGO website redesign.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="img/campus.jpg">
<meta name="theme-color" content="#1f4a33">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,500;0,7..72,600;0,7..72,700;1,7..72,500&family=Tiro+Bangla&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v=9">
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
<script src="js/site.js?v=9"></script>
</body>
</html>'''

for p in sorted(PAGES.glob("*.py")):
    ns = {"ICON": ICON, "PHONE": PHONE, "PHONE_HREF": PHONE_HREF, "EMAIL": EMAIL, "ADDR": ADDR}
    exec(p.read_text(), ns)
    (OUT / ns["FILE"]).write_text(page(ns["FILE"], ns["TITLE"], ns["DESC"], ns["BODY"], ns.get("CUR")), encoding="utf-8")
    print("wrote", ns["FILE"])
