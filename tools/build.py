#!/usr/bin/env python3
"""Assemble the four static pages from shared chrome + per-page bodies.

Edit the page bodies in tools/src/*.html and the shared header, menu and
footer in this file, then run:  python3 tools/build.py
The generated index.html, project.html, investors.html and contact.html
at the repository root are the site; don't edit them by hand.
"""
import pathlib, re, json

SRC = pathlib.Path(__file__).parent / "src"
OUT = pathlib.Path(__file__).resolve().parent.parent  # repository root

PAGES = [
    ("home", "index.html", "Hinduja National Power — 1,040 MW on the coast of Andhra Pradesh",
     "Hinduja National Power Corporation operates a 1,040 MW coal-fired power station at Palavalasa, Visakhapatnam, supplying the grids of Andhra Pradesh and Telangana.", "Home"),
    ("project", "project.html", "The Project — Palavalasa Power Station | Hinduja National Power",
     "Two 520 MW units on the Bay of Bengal: the technology, timeline, responsibilities and location of Hinduja National Power's Visakhapatnam plant.", "Project"),
    ("investors", "investors.html", "Investors — Reports, Results & Governance | Hinduja National Power",
     "Annual reports, financial results, policies, shareholder notices and board committees of Hinduja National Power Corporation Limited.", "Investors"),
    ("contact", "contact.html", "Contact — Hinduja National Power",
     "Reach Hinduja National Power: plant and corporate offices, media, careers, vendor and investor enquiries.", "Contact"),
]

NAV = [("index.html", "Home", "Power for the coast", "home"),
       ("project.html", "Project", "1,040 MW at Palavalasa", "project"),
       ("investors.html", "Investors", "Reports &amp; governance", "investors"),
       ("contact.html", "Contact", "Talk to us", "contact")]

ARROW = '<svg viewBox="0 0 18 18" aria-hidden="true"><path d="M4 14 14 4M6.5 4H14v7.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
WIRE_ARROW = f'<span class="arrow">{ARROW}{ARROW}</span>'
MARK = ('<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.5" fill="none" '
        'stroke="currentColor" stroke-width="1.5"/><path d="M4 20c5-11 9-11 16 0s11 11 16 0" fill="none" stroke="currentColor" '
        'stroke-width="1.5"/><path d="M20 1.5v37" stroke="currentColor" stroke-width="1.5"/></svg>')


def head(title, desc, fname):
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d0e0b">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="canonical" href="https://hindujanationalpower.com/{'' if fname == 'index.html' else fname}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' fill='%230d0e0b'/%3E%3Cpath d='M4 20c5-11 9-11 16 0s11 11 16 0' fill='none' stroke='%23ff4a1c' stroke-width='3'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=Hanken+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@1,6..72,300;1,6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/main.css">
<script>document.documentElement.classList.add("js");try{{if(sessionStorage.getItem("hnp-arrive")){{document.documentElement.classList.add("is-arriving");sessionStorage.removeItem("hnp-arrive")}}}}catch(e){{}}</script>
</head>"""


def chrome(page, crumb):
    links = "\n".join(
        f'      <a class="menu-link" href="{h}"{" aria-current=\"page\"" if k == page else ""} data-label="{t}"><span class="n">0{i+1}</span><span class="t"><span>{t}</span></span><span class="sub">{s}</span></a>'
        for i, (h, t, s, k) in enumerate(NAV))
    idx = [k for *_, k in NAV].index(page) + 1
    return f"""
<a class="skip" href="#main">Skip to content</a>
<div class="curtain" aria-hidden="true"><i></i><i></i><span class="curtain-label"></span></div>

<header class="nav">
  <a class="brand" href="index.html" aria-label="Hinduja National Power — home" data-label="Home">
    {MARK}
    <span class="brand-name">Hinduja National Power<small>HNPCL · Visakhapatnam</small></span>
  </a>
  <div class="nav-center" aria-hidden="true"><span class="crumb-i">0{idx} /</span><span>{crumb}</span></div>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" data-magnetic="0.25">
    <span class="txt"><span>Menu</span><span>Close</span></span>
    <span class="bars" aria-hidden="true"><i></i><i></i></span>
  </button>
</header>

<nav class="menu" id="site-menu" aria-label="Main">
  <div class="menu-links">
{links}
  </div>
  <div class="menu-aside">
    <div><h3 class="mono">Palavalasa · IST</h3><p class="menu-clock" data-clock></p></div>
    <div><h3 class="mono">Write to us</h3><a class="wire" href="contact.html" data-label="Contact">Enquiry form {WIRE_ARROW}</a></div>
    <div><h3 class="mono">Animation</h3><button class="motion-toggle" type="button" data-motion-toggle aria-pressed="true"><span class="sw" aria-hidden="true"></span>Motion: <span data-motion-label>Full</span></button></div>
    <div><h3 class="mono">Part of</h3><a class="wire" href="https://www.hindujagroup.com" target="_blank" rel="noopener">The Hinduja Group {WIRE_ARROW}</a></div>
  </div>
</nav>
"""


FOOTER = f"""
<footer class="footer">
  <div class="wrap">
    <div class="footer-cta">
      <h2 data-lines><span class="line-mask"><span class="line-inner">Let&rsquo;s talk</span></span><span class="line-mask"><span class="line-inner"><span class="serif">about&nbsp;</span>power<span class="dot">.</span></span></span></h2>
      <a class="orbit" href="contact.html" data-magnetic="0.35" data-label="Contact" aria-label="Contact Hinduja National Power">
        <svg class="orbit-text" viewBox="0 0 100 100" aria-hidden="true"><defs><path id="orbitPath" d="M50 50m-38 0a38 38 0 1 1 76 0a38 38 0 1 1-76 0"/></defs><text><textPath href="#orbitPath">Get in touch · Get in touch · Get in touch · </textPath></text></svg>
        <svg class="orbit-arrow" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 14 14 4M6.5 4H14v7.5" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>
      </a>
    </div>
    <div class="footer-grid">
      <div class="f-col-1">
        <h3 class="mono">Hinduja National Power Corporation Ltd.</h3>
        <p style="max-width:38ch;opacity:.75">A 1,040&nbsp;MW power station on the coast of Andhra Pradesh, and a member of the Hinduja Group.</p>
      </div>
      <div class="f-col-2">
        <h3 class="mono">Explore</h3>
        <ul><li><a href="index.html">Home</a></li><li><a href="project.html">Project</a></li><li><a href="investors.html">Investors</a></li><li><a href="contact.html">Contact</a></li></ul>
      </div>
      <div class="f-col-3">
        <h3 class="mono">Investors</h3>
        <ul><li><a href="investors.html#library">Annual reports</a></li><li><a href="investors.html#library">Financial results</a></li><li><a href="investors.html#library">Policies</a></li><li><a href="investors.html#governance">Governance</a></li></ul>
      </div>
      <div class="f-col-4">
        <h3 class="mono">Plant</h3>
        <address style="font-style:normal;opacity:.75">Palavalasa, Visakhapatnam District<br>Andhra Pradesh, India</address>
      </div>
    </div>
    <div class="footer-base">
      <span>&copy; <span data-year>2026</span> Hinduja National Power Corporation Ltd.</span>
      <span>A Hinduja Group company</span>
      <button class="motion-toggle" type="button" data-motion-toggle aria-pressed="true"><span class="sw" aria-hidden="true"></span>Motion: <span data-motion-label>Full</span></button>
      <a href="#main">Back to top &uarr;</a>
    </div>
    <details class="credits">
      <summary>Photo credits</summary>
      <p>Photographs are representative, used under the licences shown, until HNPCL's own photography is supplied.</p>
      <ul>{{CREDITS}}</ul>
    </details>
    <div>
    </div>
  </div>
</footer>
"""

SCRIPTS = """
<script src="js/vendor/gsap.min.js" defer></script>
<script src="js/vendor/ScrollTrigger.min.js" defer></script>
<script src="js/vendor/lenis.min.js" defer></script>
<script src="js/main.js" defer></script>
</body>
</html>
"""

DIMS = json.loads((OUT / "assets/img/dims.json").read_text()) if (OUT / "assets/img/dims.json").exists() else {}

ALTS = json.loads((OUT / "assets/img/alts.json").read_text()) if (OUT / "assets/img/alts.json").exists() else {}

def img(m):
    name, alt, eager = m.group(1), m.group(2), bool(m.group(3))
    if alt: alt = ALTS.get(name, alt)  # describe the photo actually in this spot; decorative ones stay empty
    w, h = DIMS.get(name, (1600, 1000))
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="assets/img/{name}-1600.webp" srcset="assets/img/{name}-900.webp 900w, assets/img/{name}-1600.webp 1600w" '
            f'sizes="(max-width: 820px) 100vw, 60vw" width="{w}" height="{h}" alt="{alt}" decoding="async" {lazy}>')

for key, fname, title, desc, crumb in PAGES:
    body = (SRC / f"{key}.html").read_text()
    body = body  # credits filled below
    body = re.sub(r'\{\{IMG (\S+) "([^"]*)"( eager)?\}\}', img, body)
    body = body.replace("{{WIRE_ARROW}}", WIRE_ARROW).replace("{{ARROW}}", ARROW)
    credits = json.loads((OUT / "assets/img/credits.json").read_text()) if (OUT / "assets/img/credits.json").exists() else []
    import html as _h
    cred = "".join(f'<li><a href="{_h.escape(c["url"])}" target="_blank" rel="noopener">{_h.escape(c["title"])}</a> — {_h.escape(c["artist"])}, {_h.escape(c["license"])}</li>' for c in credits)
    doc = head(title, desc, fname) + f'\n<body data-page="{key}">' + chrome(key, crumb) + body + FOOTER.replace("{{CREDITS}}", cred) + SCRIPTS
    (OUT / fname).write_text(doc)
    print("wrote", fname, len(doc))
