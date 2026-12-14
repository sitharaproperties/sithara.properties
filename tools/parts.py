"""Shared layout pieces for the Sithara Properties site generator (see tools/build.py)."""
import json, os, struct, random

SITE = 'https://sithara.properties'
PHONE = '917702400616'
PHONE_DISPLAY = '+91 77024 00616'
EMAIL = 'sitharaproperties@gmail.com'
DOCS = os.path.join(os.path.dirname(__file__), '..', 'docs')
from urllib.parse import quote


def wa(text):
    return 'https://wa.me/%s?text=%s' % (PHONE, quote(text))


# ---------- Images ----------
def _webp_size(path):
    with open(path, 'rb') as f:
        b = f.read(40)
    kind = b[12:16]
    if kind == b'VP8 ':
        w, h = struct.unpack('<HH', b[26:30]); return w & 0x3fff, h & 0x3fff
    if kind == b'VP8L':
        bits = struct.unpack('<I', b[21:25])[0]; return (bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1
    if kind == b'VP8X':
        return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1
    raise ValueError(path)


def variants(name):
    d = os.path.join(DOCS, 'assets', 'img')
    out = []
    for f in os.listdir(d):
        if f.startswith(name + '-') and f.endswith('.webp'):
            tail = f[len(name) + 1:-5]
            if tail.isdigit():
                out.append((int(tail), f))
    out.sort()
    if not out:
        raise FileNotFoundError(name)
    return out


def img(name, alt, sizes='100vw', cls='', eager=False, attrs=''):
    v = variants(name)
    w, h = _webp_size(os.path.join(DOCS, 'assets', 'img', v[-1][1]))
    srcset = ', '.join('assets/img/%s %dw' % (f, wd) for wd, f in v)
    src = 'assets/img/%s' % v[0][1] if len(v) > 1 else 'assets/img/%s' % v[-1][1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = ' class="%s"' % cls if cls else ''
    return '<img src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" %s%s%s>' % (
        src, srcset, sizes, w, h, alt, load, c, (' ' + attrs) if attrs else '')


def big(name):
    return 'assets/img/' + variants(name)[-1][1]


# ---------- Icons (32x32, stroked) ----------
IC = {
    'pool': '<path d="M3 22c3 0 3-2 6.5-2S13 22 16 22s3-2 6.5-2 3.5 2 6.5 2M3 27c3 0 3-2 6.5-2S13 27 16 27s3-2 6.5-2 3.5 2 6.5 2M10 18V7a3 3 0 0 1 6 0M19 18V7a3 3 0 0 1 6 0M10 11h9M10 15h9"/>',
    'club': '<path d="M4 28V12l12-8 12 8v16M2 28h28M12 28v-8h8v8M9 15h3M20 15h3"/>',
    'park': '<path d="M16 29V17M16 17c-5.5 0-8.5-3.6-8.5-7.5S11 2.5 16 2.5s8.5 3 8.5 7-3 7.5-8.5 7.5zM16 22l-4-3M16 24l4.5-3.5M6 29h20"/>',
    'kids': '<circle cx="16" cy="6" r="3"/><path d="M16 9v10M10 13l6 2 6-2M12 29l4-10 4 10M4 29h24"/>',
    'gym': '<path d="M3 16h26M7 10v12M11 8v16M21 8v16M25 10v12"/>',
    'yoga': '<circle cx="16" cy="6" r="2.8"/><path d="M16 9v8M8 14l8 3 8-3M6 26c3-3 6-5 10-5s7 2 10 5M4 27h24"/>',
    'spa': '<path d="M16 28c-6 0-11-4-12-10 5 0 9 2 12 6 3-4 7-6 12-6-1 6-6 10-12 10zM16 24c-4-4-4-12 0-19 4 7 4 15 0 19z"/>',
    'court': '<rect x="4" y="7" width="24" height="18"/><path d="M16 7v18M4 16h24M10 12v8M22 12v8"/>',
    'shield': '<path d="M16 3l11 4v8c0 7-5 12-11 14C10 27 5 22 5 15V7z"/><path d="M11 16l3.5 3.5L21 13"/>',
    'cctv': '<path d="M4 9l18-4 2 7-18 4zM9 15l1.5 5M6 22h8M22 10l5 2-1 4-5-1"/>',
    'run': '<circle cx="19" cy="5" r="2.6"/><path d="M12 29l4-8 4 3v5M8 16l5-5 5 2 3 4 4 1M16 21l-2-7"/>',
    'games': '<rect x="3" y="10" width="26" height="14" rx="7"/><path d="M10 14v6M7 17h6M21 15h.1M24 18h.1"/>',
    'amph': '<path d="M3 26c0-7 6-13 13-13s13 6 13 13M7 26c0-5 4-9 9-9s9 4 9 9M11 26c0-3 2-5 5-5s5 2 5 5M2 26h28"/>',
    'book': '<path d="M4 6h9a3 3 0 0 1 3 3v19a3 3 0 0 0-3-3H4zM28 6h-9a3 3 0 0 0-3 3v19a3 3 0 0 1 3-3h9z"/>',
    'cricket': '<path d="M6 26L22 10l3 3L9 29zM22 10l4-4"/><circle cx="24" cy="24" r="3"/>',
    'banquet': '<path d="M5 14h22M7 14l2-6h14l2 6M8 14v14M24 14v14M12 22h8M16 4v4"/>',
    'cafe': '<path d="M5 12h18v8a7 7 0 0 1-7 7h-4a7 7 0 0 1-7-7zM23 14h2.5a3.5 3.5 0 0 1 0 7H22M10 4c-1 2 1 3 0 5M15 4c-1 2 1 3 0 5"/>',
    'store': '<path d="M4 12l2-7h20l2 7M4 12h24M6 12v16h20V12M12 28v-8h8v8"/>',
    'work': '<rect x="4" y="9" width="24" height="19"/><path d="M11 9V5h10v4M4 17h24M14 17v3h4v-3"/>',
    'edu': '<path d="M2 12l14-6 14 6-14 6zM8 15v7c4 3 12 3 16 0v-7M28 13v8"/>',
    'health': '<rect x="4" y="4" width="24" height="24" rx="3"/><path d="M16 10v12M10 16h12"/>',
    'leisure': '<path d="M8 11h16l-2 17H10zM12 11V8a4 4 0 0 1 8 0v3"/>',
    'globe': '<circle cx="16" cy="16" r="12"/><path d="M4 16h24M16 4c4 4 4 20 0 24M16 4c-4 4-4 20 0 24"/>',
    'cloud': '<path d="M9 24a6 6 0 0 1-.6-12A8 8 0 0 1 24 11a6.5 6.5 0 0 1-.5 13z"/>',
    'key': '<circle cx="10" cy="16" r="6"/><path d="M16 16h13M24 16v5M28 16v4"/>',
    'chat': '<path d="M5 6h22v15H13l-6 5v-5H5z"/><path d="M10 12h12M10 16h8"/>',
    'pin': '<path d="M16 29s-9-8.5-9-15a9 9 0 0 1 18 0c0 6.5-9 15-9 15z"/><circle cx="16" cy="14" r="3.2"/>',
    'phone': '<path d="M7 4h5l2 6-3 2a16 16 0 0 0 9 9l2-3 6 2v5a3 3 0 0 1-3 3C14 28 4 18 4 7a3 3 0 0 1 3-3z"/>',
    'mail': '<rect x="3" y="7" width="26" height="18"/><path d="M3 8l13 10L29 8"/>',
    'wa': '<path d="M5 27l1.6-5.6A11.5 11.5 0 1 1 11 26z"/><path d="M12 10.5c-.6 0-1.6.8-1.6 2.3 0 3 4.4 8.4 9.3 8.6 1.5 0 2.4-1.1 2.4-1.8l-2.6-1.4-1.3 1.2c-1.6-.5-3.6-2.5-4.2-4.2l1.2-1.3-1.4-2.6z"/>',
    'tick': '<path d="M5 16l7 7L27 8"/>',
    'compass': '<circle cx="16" cy="16" r="12"/><path d="M20.5 11.5l-3 6-6 3 3-6z"/>',
    'doc': '<path d="M8 3h11l6 6v20H8zM19 3v6h6M12 16h10M12 20h10M12 24h6"/>',
    'hand': '<path d="M3 18l6-5 6 1 5 4-2 2-5-2M3 18v8h5l6 2 13-7-2-3-8 3M18 9a3.5 3.5 0 1 0-1-6.8A3.5 3.5 0 1 0 18 9z"/>',
    'lift': '<rect x="7" y="3" width="18" height="26"/><path d="M16 3v26M11 13l2-3 2 3M17 18l2 3 2-3"/>',
}
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.04 3C9 3 3.3 8.7 3.3 15.7c0 2.3.6 4.4 1.7 6.3L3.2 29l7.2-1.9a12.7 12.7 0 0 0 5.6 1.4h.01c7 0 12.7-5.7 12.7-12.7S23 3 16.04 3zm0 23.2h-.01a10.5 10.5 0 0 1-5.4-1.5l-.4-.2-4.2 1.1 1.1-4.1-.3-.4a10.4 10.4 0 0 1-1.6-5.6c0-5.8 4.7-10.5 10.6-10.5a10.5 10.5 0 0 1 10.5 10.5c0 5.8-4.7 10.7-10.4 10.7zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.6 8.6 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.8.4 3.6 3.6 0 0 0-1.1 2.6 6.2 6.2 0 0 0 1.3 3.3c.2.2 2.2 3.4 5.4 4.8 2 .9 2.8.9 3.8.8.6-.1 1.9-.8 2.2-1.5s.3-1.3.2-1.5-.3-.3-.6-.4z"/></svg>'


def icon(k):
    return '<svg viewBox="0 0 32 32" aria-hidden="true">%s</svg>' % IC[k]


# ---------- Head / header / footer ----------
NAV = [('index.html', 'Home'), ('projects.html', 'Projects'), ('ameya-by-tattva.html', 'Ameya'), ('about.html', 'About Razak'), ('gallery.html', 'Gallery'), ('contact.html', 'Contact')]

ORG = {
    '@context': 'https://schema.org', '@type': 'RealEstateAgent', '@id': SITE + '/#org',
    'name': 'Sithara Properties', 'alternateName': 'Sithara Properties Hyderabad', 'url': SITE + '/',
    'logo': SITE + '/assets/img/sithara-logo.png', 'image': SITE + '/assets/og/og-home.jpg',
    'description': 'Hyderabad real estate advisory for premium villas and high-rise residences. Authorised sales partner for Ameya by Tattva, SMR Vinay Iconia and Vessella Woods.',
    'slogan': 'Discover | Invest | Own', 'telephone': '+91-77024-00616', 'email': EMAIL,
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
    'areaServed': {'@type': 'City', 'name': 'Hyderabad'},
    'founder': {'@type': 'Person', '@id': SITE + '/about.html#razak', 'name': 'Razak Shaik'},
    'knowsLanguage': ['en', 'hi', 'te'],
    'contactPoint': {'@type': 'ContactPoint', 'telephone': '+91-77024-00616', 'contactType': 'sales', 'areaServed': 'IN', 'availableLanguage': ['English', 'Hindi', 'Telugu']},
}


def head(title, desc, path, og='og-home.jpg', ld=None, preload=None, og_alt='Sithara Properties, Hyderabad'):
    url = SITE + '/' + ('' if path == 'index.html' else path)
    lds = [ORG] + (ld or [])
    ldjson = ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in lds)
    pre = ''
    if preload:
        for (href, srcset, sizes, media) in preload:
            pre += '<link rel="preload" as="image" href="%s" imagesrcset="%s" imagesizes="%s"%s fetchpriority="high">\n' % (
                href, srcset, sizes, (' media="%s"' % media) if media else '')
    return '''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b0a08">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sithara Properties">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(site)s/assets/og/%(og)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(og_alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(site)s/assets/og/%(og)s">
<meta name="geo.region" content="IN-TG">
<meta name="geo.placename" content="Hyderabad">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/corm.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mont.woff2" as="font" type="font/woff2" crossorigin>
%(pre)s<link rel="stylesheet" href="assets/css/site.css?v=%(ver)s">
<script>document.documentElement.className+=' js'</script>
<script src="assets/js/site.js?v=%(ver)s" defer></script>
%(ld)s</head>
''' % dict(title=title, desc=desc, url=url, og=og, site=SITE, pre=pre, ld=ldjson, ver=VERSION, og_alt=og_alt)


VERSION = '1'


def header(cur, solid=False):
    links = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == cur else '', t) for h, t in NAV)
    mlinks = ''.join('<a href="%s"%s>%s</a>' % (h, ' class="cur"' if h == cur else '', t) for h, t in NAV)
    return '''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr%s">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Sithara Properties, home">
      <img src="assets/img/emblem-160.webp" width="127" height="160" alt="">
      <span class="wm"><b>SITHARA</b><small>PROPERTIES</small></span>
    </a>
    <nav class="nav" aria-label="Main">%s</nav>
    <a class="btn" href="%s" target="_blank" rel="noopener">Book a visit</a>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
</header>
<nav class="mnav" id="mnav" aria-label="Mobile">%s
  <div class="mfoot"><a href="tel:+%s" style="font:500 15px var(--sans);opacity:1;transform:none">%s</a><span>Hyderabad · English · हिन्दी · తెలుగు</span></div>
</nav>
''' % (' solid' if solid else '', links, wa('Hello Sithara Properties, I would like to book a private site visit.'), mlinks, PHONE, PHONE_DISPLAY)


def footer():
    return '''<footer class="ftr">
  <div class="wrap">
    <div class="top">
      <div>
        <a class="logo" href="index.html" aria-label="Sithara Properties"><img src="assets/img/sithara-logo-480.webp" width="480" height="440" alt="Sithara Properties, Discover, Invest, Own" loading="lazy"></a>
        <p>A Hyderabad real estate advisory for premium villas and high-rise residences, led by Razak Shaik.</p>
      </div>
      <div>
        <h4>Projects</h4>
        <ul><li><a href="ameya-by-tattva.html">Ameya by Tattva</a></li><li><a href="smr-vinay-iconia.html">SMR Vinay Iconia</a></li><li><a href="vessella-woods.html">Vessella Woods</a></li><li><a href="orange-county-miyapur.html">Orange County <span class="muted">(sold out)</span></a></li></ul>
      </div>
      <div>
        <h4>Explore</h4>
        <ul><li><a href="projects.html">All projects</a></li><li><a href="about.html">About Razak</a></li><li><a href="gallery.html">Gallery</a></li><li><a href="index.html#locations">Locations</a></li><li><a href="contact.html">Contact</a></li></ul>
      </div>
      <div>
        <h4>Talk to us</h4>
        <ul><li><a href="tel:+%(p)s">%(pd)s</a></li><li><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:%(e)s">%(e)s</a></li><li>Hyderabad, Telangana</li><li class="muted">English · हिन्दी · తెలుగు</li></ul>
      </div>
    </div>
    <div class="bot">
      <span>© <span data-year>2026</span> Sithara Properties. All rights reserved.</span>
      <span>We only represent RERA-registered projects. Images are artistic impressions. <a href="privacy-terms.html">Privacy &amp; Terms</a></span>
    </div>
  </div>
</footer>
<a class="wa-fab" href="%(wa)s" target="_blank" rel="noopener" aria-label="Chat with Sithara Properties on WhatsApp">%(wasvg)s</a>
</body>
</html>
''' % dict(p=PHONE, pd=PHONE_DISPLAY, e=EMAIL, wa=wa('Hello Sithara Properties, I have an enquiry.'), wasvg=WA_SVG)


PROJECT_OPTS = ['Ameya by Tattva', 'SMR Vinay Iconia', 'Vessella Woods']


def enquiry(title='Book a private site visit', text=None, preset=None, bg='ameya-street'):
    text = text or 'Share a few details and Razak or the team will call you back. Prefer to talk now? Call <a class="gold" href="tel:+%s">%s</a>.' % (PHONE, PHONE_DISPLAY)
    opts = '<option value="">Not sure yet</option>' + ''.join('<option%s>%s</option>' % (' selected' if p == preset else '', p) for p in PROJECT_OPTS)
    uid = (preset or 'x').split()[0].lower()
    return '''<section class="sec enq" id="enquire" aria-labelledby="enq-%(u)s">
  <div class="bgimg" aria-hidden="true">%(bg)s</div>
  <div class="wrap split">
    <div data-r>
      <span class="eyebrow">Enquire</span>
      <h2 class="h2" id="enq-%(u)s" style="margin:20px 0 22px">%(title)s</h2>
      <p class="lead">%(text)s</p>
      <ul class="contact-list" style="margin-top:30px;max-width:420px">
        <li>%(ic_wa)s<div><small>WhatsApp</small><a href="%(wa)s" target="_blank" rel="noopener">Chat with us</a></div></li>
        <li>%(ic_ch)s<div><small>We speak</small><p>English, हिन्दी, తెలుగు</p></div></li>
      </ul>
    </div>
%(form)s  </div>
</section>
''' % dict(u=uid, title=title, text=text, opts=opts, wa=wa('Hello Sithara Properties, I have an enquiry.'),
           ic_wa=icon('wa'), ic_ch=icon('chat'), bg=img(bg, '', '100vw'), form=form_html(preset))


def form_html(preset=None, uid=None):
    opts = '<option value="">Not sure yet</option>' + ''.join('<option%s>%s</option>' % (' selected' if p == preset else '', p) for p in PROJECT_OPTS)
    uid = uid or (preset or 'x').split()[0].lower()
    return '''    <form class="form" novalidate data-r data-d="2">
      <div class="field"><label for="n-%(u)s">Your name</label><input id="n-%(u)s" name="name" autocomplete="name" required placeholder="Full name"></div>
      <div class="field"><label for="p-%(u)s">Phone</label><input id="p-%(u)s" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+91"></div>
      <div class="field"><label for="j-%(u)s">Project</label><select id="j-%(u)s" name="project">%(opts)s</select></div>
      <div class="field"><label for="d-%(u)s">Preferred visit date</label><input id="d-%(u)s" name="date" type="date"></div>
      <div class="field full"><label for="m-%(u)s">Message <span class="muted">(optional)</span></label><textarea id="m-%(u)s" name="message" rows="2" placeholder="Budget, configuration, questions"></textarea></div>
      <p class="msg" role="status" aria-live="polite"></p>
      <div class="full"><button class="btn" type="submit">Send on WhatsApp <span class="arr">→</span></button></div>
      <p class="fine">This opens WhatsApp with your details filled in. Nothing is stored on this website. <a href="privacy-terms.html">Privacy</a></p>
    </form>
''' % dict(u=uid, opts=opts)


def crumbs(items):
    parts = ['<a href="index.html">Home</a>']
    for h, t in items:
        parts.append('<a href="%s">%s</a>' % (h, t) if h else '<span style="margin:0;color:inherit">%s</span>' % t)
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span>/</span>'.join(parts) + '</nav>'


def breadcrumb_ld(items):
    el = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
    for i, (h, t) in enumerate(items):
        el.append({'@type': 'ListItem', 'position': i + 2, 'name': t, 'item': SITE + '/' + h})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': el}


# ---------- Line-art graphics ----------
def skyline_svg():
    """Gold line-art skyline for SMR Vinay Iconia (illustrative)."""
    rnd = random.Random(7)
    towers = [(20, 330, 70), (100, 250, 80), (192, 190, 74), (276, 120, 96), (384, 170, 84), (480, 90, 104), (596, 150, 86), (694, 230, 80), (786, 300, 70)]
    g, wins = [], []
    for x, top, wd in towers:
        g.append('<rect x="%d" y="%d" width="%d" height="%d"/>' % (x, top, wd, 460 - top))
        g.append('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x + 8, top, x + 8, 460))
        cols = max(3, wd // 18)
        for r in range(top + 18, 450, 22):
            for c in range(cols):
                if rnd.random() < .16:
                    cx = x + 14 + c * ((wd - 22) / cols)
                    tw = ' twinkle' if rnd.random() < .25 else ''
                    wins.append('<rect class="win%s" x="%.0f" y="%d" width="10" height="7" style="transition-delay:%.2fs;animation-delay:%.1fs"/>' % (tw, cx, r, 1.2 + rnd.random() * 1.6, rnd.random() * 4))
    return '''<svg viewBox="0 0 880 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d9a0"/><stop offset="1" stop-color="#9c7533"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#0b0a08" stop-opacity="0"/><stop offset="1" stop-color="#0b0a08" stop-opacity=".9"/></linearGradient></defs>
<g class="draw" fill="none" stroke="url(#gl)" stroke-width="1.3">%s<line x1="0" y1="460" x2="880" y2="460"/></g>
<g fill="#e3c27e">%s</g>
<rect width="880" height="500" fill="url(#fade)"/>
</svg>''' % (''.join(g), ''.join(wins))


def villa_svg():
    """Gold line-art villa with palms for Vessella Woods (illustrative)."""
    palm = lambda x, h, s: (
        '<path d="M{x} 440 C{a} {b} {c} {d} {e} {f}"/>'.format(x=x, a=x - 6 * s, b=440 - h * .45, c=x + 4 * s, d=440 - h * .8, e=x + 2 * s, f=440 - h) +
        ''.join('<path d="M{px} {py} q{qx} {qy} {ex} {ey}"/>'.format(px=x + 2 * s, py=440 - h, qx=dx * .5, qy=-18, ex=dx, ey=dy) for dx, dy in [(-58, 22), (-44, 40), (-20, 52), (52, 24), (40, 44), (18, 54), (-30, -6), (30, -8)]))
    return '''<svg viewBox="0 0 880 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d9a0"/><stop offset="1" stop-color="#a77d38"/></linearGradient>
<linearGradient id="wf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e7c887" stop-opacity=".85"/><stop offset="1" stop-color="#8d6a2e" stop-opacity=".55"/></linearGradient></defs>
<g class="draw" fill="none" stroke="url(#gv)" stroke-width="1.4" stroke-linecap="round">
<line x1="40" y1="440" x2="840" y2="440"/>
<rect x="300" y="128" width="190" height="72"/><line x1="286" y1="128" x2="504" y2="128"/>
<rect x="250" y="200" width="300" height="100"/><line x1="232" y1="200" x2="566" y2="200"/>
<rect x="520" y="226" width="120" height="74"/><line x1="508" y1="226" x2="652" y2="226"/>
<rect x="262" y="300" width="360" height="140"/><line x1="246" y1="300" x2="636" y2="300"/>
<rect x="450" y="335" width="34" height="105"/>
<path d="M270 300v140M278 300v140M286 300v140"/>
%s%s%s
</g>
<g fill="url(#wf)">
<rect class="win" x="318" y="142" width="48" height="46" style="transition-delay:1.6s"/><rect class="win" x="372" y="142" width="48" height="46" style="transition-delay:1.7s"/><rect class="win" x="426" y="142" width="48" height="46" style="transition-delay:1.8s"/>
<rect class="win" x="270" y="218" width="54" height="66" style="transition-delay:1.9s"/><rect class="win" x="330" y="218" width="54" height="66" style="transition-delay:2s"/><rect class="win" x="408" y="218" width="54" height="66" style="transition-delay:2.1s"/><rect class="win" x="468" y="218" width="54" height="66" style="transition-delay:2.2s"/>
<rect class="win" x="538" y="240" width="44" height="48" style="transition-delay:2.3s"/><rect class="win" x="588" y="240" width="44" height="48" style="transition-delay:2.4s"/>
<rect class="win" x="300" y="318" width="64" height="112" style="transition-delay:2.5s"/><rect class="win" x="370" y="318" width="64" height="112" style="transition-delay:2.6s"/><rect class="win" x="500" y="318" width="54" height="112" style="transition-delay:2.7s"/><rect class="win" x="558" y="318" width="54" height="112" style="transition-delay:2.8s"/>
</g>
</svg>''' % (palm(150, 250, 1), palm(730, 270, 1), palm(800, 190, -1))


def tower_svg():
    """Line-art mid-rise for Orange County (illustrative)."""
    g = ['<rect x="330" y="110" width="220" height="330"/>', '<line x1="40" y1="440" x2="840" y2="440"/>', '<rect x="250" y="210" width="80" height="230"/>', '<rect x="550" y="180" width="90" height="260"/>']
    w = []
    for r in range(130, 420, 30):
        for c in range(5):
            w.append('<rect class="win" x="%d" y="%d" width="26" height="14" style="transition-delay:%.1fs"/>' % (346 + c * 40, r, 1.2 + (r % 7) * .15 + c * .08))
    return '''<svg viewBox="0 0 880 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<g class="draw" fill="none" stroke="#c9a45c" stroke-width="1.3">%s</g><g fill="#c9a45c" opacity=".55">%s</g></svg>''' % (''.join(g), ''.join(w))


def map_svg():
    """Stylised, not-to-scale map of Hyderabad with the Outer Ring Road and our projects."""
    pins = [
        ('ameya-by-tattva.html', 'Ameya by Tattva', 'Patancheru · Sansa County', 238, 168, 'start', 16, -26),
        ('smr-vinay-iconia.html', 'SMR Vinay Iconia', 'Kondapur', 414, 256, 'end', -16, 4),
        ('vessella-woods.html', 'Vessella Woods', 'Kondapur', 444, 284, 'start', 16, 14),
        ('orange-county-miyapur.html', 'Orange County', 'Miyapur · sold out', 384, 206, 'start', 16, 2),
    ]
    p = ''
    for i, (href, name, sub, x, y, anchor, dx, dy) in enumerate(pins):
        p += '''<a href="%s" class="pin" aria-label="%s, %s"><circle class="pulse" cx="%d" cy="%d" r="9" style="animation-delay:%.1fs"/><circle class="dot" cx="%d" cy="%d" r="5.5"/>
<text class="pl" x="%d" y="%d" text-anchor="%s">%s</text><text x="%d" y="%d" text-anchor="%s">%s</text></a>''' % (
            href, name, sub, x, y, i * .6, x, y, x + dx, y + dy, anchor, name, x + dx, y + dy + 20, anchor, sub)
    marks = [('Gachibowli', 372, 340), ('HITEC City', 486, 262), ('Financial District', 336, 372), ('Charminar', 566, 392), ('RGI Airport', 520, 598)]
    m = ''.join('<circle cx="%d" cy="%d" r="2.5" fill="#8d8574"/><text class="sm" x="%d" y="%d">%s</text>' % (x, y, x + 9, y + 4, t) for t, x, y in marks)
    return '''<svg viewBox="130 70 780 590" role="img" aria-labelledby="maptitle">
<title id="maptitle">Map of Hyderabad showing the Outer Ring Road and the locations of Ameya by Tattva, SMR Vinay Iconia, Vessella Woods and Orange County. Not to scale.</title>
<g class="draw" fill="none">
<circle cx="520" cy="360" r="252" stroke="#c9a45c" stroke-width="1.6" stroke-dasharray="1 0"/>
<circle cx="520" cy="360" r="150" stroke="rgba(201,164,92,.25)" stroke-width="1"/>
<path d="M520 360 L120 120 M520 360 L880 110 M520 360 L540 660 M520 360 L960 420 M520 360 L60 470" stroke="rgba(201,164,92,.16)" stroke-width="1"/>

</g>
<text class="sm" x="520" y="96" text-anchor="middle">Outer Ring Road</text>
<ellipse cx="552" cy="326" rx="16" ry="10" fill="rgba(120,160,200,.3)"/><text class="sm" x="574" y="330">Hussain Sagar</text>
%s%s
<text class="sm" x="900" y="650" text-anchor="end">Not to scale</text>
</svg>''' % (m, p)
