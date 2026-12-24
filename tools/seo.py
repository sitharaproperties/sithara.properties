"""What search engines and AI assistants read: structured data, buyer questions, plan lists,
Markdown copies of the pages, llms.txt, sitemap and robots.txt. Called from build.py.

FACTS is the one place for the figures used here. check() stops the build if a figure
in it no longer appears on the project's page, so the two cannot drift apart."""
import datetime, hashlib, json, os, re
from html import escape, unescape
from parts import SITE, PHONE_DISPLAY, PHONE, EMAIL, DOCS, big, img, wa
from ux import load, km

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = 'December 2026'
INDEXNOW_KEY = 'b7e1c94f20d64a3e8f5a61d3907c2be8'
RERA_SITE = 'https://rera.telangana.gov.in'

FACTS = {
    'ameya': dict(
        file='ameya-by-tattva', name='Ameya by Tattva', dev='Tattva Developers', place='Sansa County, Patancheru, Hyderabad', status='Now selling',
        summary='116 gated 4 BHK triplex villas on 11.98 acres inside the Sansa County township, Patancheru, west Hyderabad.',
        facts=[('Homes', '116 triplex villas, 4 BHK, ground + 2 floors'), ('Site', '11.98 acres'), ('Plots', '267 sq.yd. and larger'),
               ('Built-up area', '3,335 sq.ft. (east-facing) and 3,424 sq.ft. (west-facing)'), ('Price', 'From ₹2.09 Cr*, at a base rate of ₹6,250 per sq.ft. *Facing premium, amenities and clubhouse charges, GST, legal, corpus and maintenance are extra.'),
               ('Approvals', 'TS RERA P01100011014, HMDA approved'), ('Clubhouse', '21,800+ sq.ft.'), ('Central park', '2,100 sq.yd.')],
        near='ORR Exit 3 about 15 minutes, Financial District 40 minutes, Gachibowli 45 minutes (travel times from the developer\'s brochure)',
        must=['11.98', '116', '267', '3,335', '3,424', '₹2.09 Cr', '₹6,250', 'P01100011014', '21,800', '2,100', '15 min', '40 min', '45 min', 'EV charging point', 'indoor hydraulic lift']),
    'iconia': dict(
        file='smr-vinay-iconia', name='SMR Vinay Iconia', dev='SMR Holdings', place='Masjid Banda Main Road, Kondapur, Hyderabad 500084', status='Now selling',
        summary='2, 3 and 4 BHK apartments in 11 towers of up to 35 storeys on 22 acres in Kondapur, near Gachibowli and HITEC City.',
        facts=[('Homes', '2,500+ apartments in 11 towers, up to 35 storeys'), ('Site', '22 acres'), ('Built-up area', '1,360 to 3,550 sq.ft.'),
               ('Price', 'From ₹1.23 Cr*. *Subject to availability. Price depends on tower, floor, facing and size. GST, registration, corpus and maintenance are extra.'),
               ('Approvals', 'GHMC approved, TG RERA registered tower by tower'), ('Clubhouses', '2')],
        near=None, must=['22', '11', '35', '2,500+', '1,360', '3,550', '₹1.23 Cr', 'GHMC approved', 'P02400000069', 'P02400000195', 'P02400002207', 'P02400002272']),
    'vessella': dict(
        file='vessella-woods', name='Vessella Woods', dev='Vessella Group', place='Narne Estates, Kondapur, Hyderabad', status='Ready to move',
        summary='82 completed 4 BHK villas on 9.1 acres in Kondapur, with the clubhouse already in use.',
        facts=[('Homes', '82 villas, 4 BHK, ground + 2 floors, ready to move in'), ('Site', '9.1 acres'), ('Plots', '228 to 340 sq.yd.'), ('Built-up area', '3,243 to 4,467 sq.ft.'),
               ('Layouts', '19 (11 east-facing, 8 west-facing)'), ('Price', 'On request. It depends on the plot, the facing and the villa.'), ('Approvals', 'TG RERA P02400000018')],
        near=None, must=['82', '9.1', '228 to 340', '3,243 to 4,467', 'P02400000018', 'hydraulic lift in every villa', 'Narne Estates']),
}


def _road(k):
    return 'HITEC City is about %d km away by road, Gachibowli %d km, the Financial District %d km and RGI Airport %d km.' % tuple(km(k, d) for d in ('hitec', 'gachi', 'fin', 'air'))


FAQ = {
    'ameya': [
        ('What is the price of a villa at Ameya by Tattva?', 'Prices start from ₹2.09 Cr*, at a base rate of ₹6,250 per sq.ft. *Facing premium, amenities and clubhouse charges, GST, legal, corpus and maintenance are extra. Ask us for the full cost of a specific villa in writing.'),
        ('Where is Ameya, and how long is the drive to work?', 'Ameya is inside the Sansa County township in Patancheru, west Hyderabad. The developer\'s brochure puts ORR Exit 3 at 15 minutes, the Financial District at 40 and Gachibowli at 45. ' + _road('ameya')),
        ('How big are the villas and plots?', 'Every villa is a 4 BHK triplex on a plot of 267 sq.yd. or more. East-facing villas have 3,335 sq.ft. of built-up area and west-facing villas 3,424 sq.ft., over three floors.'),
        ('Is Ameya RERA registered?', 'Yes. The TS RERA registration number is P01100011014, and the project is HMDA approved. You can check any registration at rera.telangana.gov.in.'),
        ('Can I add a lift or charge an electric car at home?', 'Yes. The specification includes space and conduit for an indoor hydraulic lift, an EV charging point, 100% power backup and provision for solar power.'),
        ('What is in the clubhouse?', 'The clubhouse has over 21,800 sq.ft. with a pool, gym, spa, yoga deck, badminton courts, banquet hall, café and crèche. Outside, a 2,100 sq.yd. central park sits at the heart of the community.'),
    ],
    'iconia': [
        ('What is the price of a flat at SMR Vinay Iconia?', 'Prices start from ₹1.23 Cr*. *Subject to availability. The price depends on tower, floor, facing and size, and GST, registration, corpus and maintenance are extra. Ask us for the current price of a specific home.'),
        ('Which Iconia towers are ready now?', 'The developer lists Stanley as ready to move in, and Hamilton and Logan as ready for handover. Shivalik and Everest are under construction. We confirm the status before every visit.'),
        ('What sizes are available?', 'Homes run from 1,360 to 3,550 sq.ft. The 2 BHK plans start at 1,360 sq.ft., 3 BHK plans at 1,650 sq.ft. and 4 BHK plans at 2,465 sq.ft. All 51 published floor plans are on this page.'),
        ('Where is SMR Vinay Iconia?', 'On Masjid Banda Main Road in Kondapur, close to the Botanical Garden and AMB Cinemas. ' + _road('iconia')),
        ('What are the RERA numbers for Iconia?', 'Each tower is registered separately with TG RERA: Stanley P02400000069, Hamilton and Logan P02400000195, Shivalik P02400002207 and Everest P02400002272. You can check them at rera.telangana.gov.in.'),
        ('What facilities does Iconia have?', 'Two clubhouses, a cricket ground, swimming pool, tennis and indoor badminton courts, a gymnasium, a banquet hall, an amphitheatre, a temple and a three-level basement with visitor parking.'),
    ],
    'vessella': [
        ('Is Vessella Woods ready to move in?', 'Yes. All 82 villas are complete, the clubhouse is running and families already live there, so you can walk through a villa before you decide.'),
        ('What is the price of a villa at Vessella Woods?', 'Prices are shared on request, because they depend on the plot, the facing and the villa itself. Call or WhatsApp us on %s for what is on offer today.' % PHONE_DISPLAY),
        ('How big are the villas and plots?', 'Villas have 3,243 to 4,467 sq.ft. of built-up area on plots of 228 to 340 sq.yd. There are 19 layouts, 11 facing east and 8 facing west.'),
        ('Where is Vessella Woods?', 'In Narne Estates at the northern edge of Kondapur, Hyderabad. ' + _road('vessella')),
        ('Does each villa have a lift?', 'Each villa is built with provision for a hydraulic lift. Whether one is already installed varies from villa to villa, so ask us about the one you like.'),
        ('Is Vessella Woods RERA registered?', 'Yes. The TG RERA registration number is P02400000018. You can check it at rera.telangana.gov.in.'),
    ],
}


def faq_section(key):
    items = ''.join('<details%s><summary>%s</summary><div class="body"><p>%s</p></div></details>' % (' open' if i == 0 else '', escape(q, False), escape(a, False)) for i, (q, a) in enumerate(FAQ[key]))
    return '''<section class="sec" id="questions">
  <div class="wrap split" style="align-items:start">
    <div><h2 class="h2" style="margin:0 0 22px" data-r>Asked at <span class="gold it">every first visit.</span></h2>
      <p class="lead" data-r data-d="1">Straight answers about %s. If yours is not here, <a class="gold" href="%s" target="_blank" rel="noopener">ask us on WhatsApp</a>.</p>
      <p class="note" style="margin-top:18px;color:#8d8574">Project facts as published by the developer, starting prices as quoted by Sithara Properties, checked %s. Distances are approximate.</p></div>
    <div class="acc dk" data-r data-d="2">%s</div>
  </div>
</section>''' % (FACTS[key]['name'], wa('Hello Sithara Properties, I have a question about %s.' % FACTS[key]['name']), CHECKED, items)


# ---------- Floor plans as plain links ----------
def _iconia_plans():
    return sorted(load('iconia_plans.json'), key=lambda p: (float(p['bhk']), p['area'], p['tower'], p['type']))


def plan_list(key):
    if key == 'iconia':
        rows = _iconia_plans(); head = ('Home', 'Tower', 'Facing', 'Area', 'Plan')
        body = ''.join('<tr><td>%s BHK%s</td><td>%s</td><td>%s</td><td>%s sq.ft.</td><td><a href="%s" data-lb data-cap="%s">%s</a></td></tr>' % (
            p['bhk'], ', type ' + p['type'] if p['type'] else '', p['tower'], p['facing'], format(p['area'], ','), p['src'],
            'SMR Vinay Iconia, Tower %s: %s BHK, %s sq.ft.' % (p['tower'], p['bhk'], format(p['area'], ',')), 'View plan<span class="sr">, Tower %s %s BHK %s sq.ft.</span>' % (p['tower'], p['bhk'], format(p['area'], ','))) for p in rows)
    else:
        rows = load('woods_plans.json'); head = ('Plot', 'Facing', 'Built-up area', 'Plans')
        body = ''.join('<tr><td>%d sq.yd.</td><td>%s</td><td>%s sq.ft.</td><td>%s</td></tr>' % (p['plot'], p['facing'], format(p['total'], ','), ', '.join(
            '<a href="%s" data-lb data-cap="Vessella Woods, %s-facing %d sq.yd. villa: %s">%s</a>' % (v['src'], p['facing'], p['plot'], v['label'].lower(), v['label'].replace(' floor', '')) for v in p['views'])) for p in rows)
    return '''<div class="acc planlist"><details><summary>All %d %s in one list</summary><div class="body" data-gallery><div tabindex="0" role="region" aria-label="Floor plan list"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div></details></div>''' % (
        len(rows), 'floor plans' if key == 'iconia' else 'villa layouts', ''.join('<th scope="col">%s</th>' % h for h in head), body)


# ---------- Structured data ----------
def _qv(v, unit):
    return {'@type': 'QuantitativeValue', 'value': v, 'unitCode': unit}


def _plans_ld(key):
    if key == 'ameya':
        return [{'@type': 'FloorPlan', 'name': '%s-facing 4 BHK triplex villa' % f, 'numberOfBedrooms': 4, 'floorSize': _qv(a, 'FTK'), 'layoutImage': SITE + '/' + big('ameya-plan-%s-gf' % f.lower())} for f, a in (('East', 3335), ('West', 3424))]
    if key == 'iconia':
        return [{'@type': 'FloorPlan', 'name': 'Tower %s, %s BHK, %s-facing' % (p['tower'], p['bhk'], p['facing'].lower()), 'numberOfBedrooms': int(float(p['bhk'])), 'floorSize': _qv(p['area'], 'FTK'), 'layoutImage': SITE + '/' + p['src']} for p in _iconia_plans()]
    return [{'@type': 'FloorPlan', 'name': '%s-facing 4 BHK villa on %d sq.yd.' % (p['facing'], p['plot']), 'numberOfBedrooms': 4, 'floorSize': _qv(p['total'], 'FTK'), 'layoutImage': SITE + '/' + p['views'][0]['src']} for p in load('woods_plans.json')]


def project_ld(key, node, reras, photos):
    """Adds the shared fields to a project's node and returns it with its questions."""
    f = FACTS[key]; url = SITE + '/' + f['file'] + '.html'
    la, lo = load('routes.json')['origins'][key]
    node = dict(node, **{
        'geo': {'@type': 'GeoCoordinates', 'latitude': la, 'longitude': lo}, 'hasMap': 'https://www.google.com/maps/search/?api=1&query=%s,%s' % (la, lo), 'mainEntityOfPage': {'@id': url},
        'identifier': [{'@type': 'PropertyValue', 'propertyID': 'Telangana RERA', 'name': n, 'value': v} for n, v in reras],
        'additionalProperty': [{'@type': 'PropertyValue', 'name': k, 'value': v} for k, v in [('Developer', f['dev']), ('Status', f['status'])] + [x for x in f['facts'] if x[0] not in ('Price', 'Approvals')]],
        'accommodationFloorPlan': _plans_ld(key),
        'photo': [{'@type': 'ImageObject', 'contentUrl': SITE + '/' + big(n), 'caption': c, 'creditText': f['dev']} for n, c in photos]})
    faq = {'@type': 'FAQPage', '@id': url + '#questions', 'isPartOf': {'@id': url}, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[key]]}
    return [node, faq]


def check(pages):
    for k, f in FACTS.items():
        html = pages[f['file'] + '.html']
        html = unescape(re.sub(r'<[^>]+>', '', re.sub(r'<section class="sec" id="questions">.*?</section>|<script.*?</script>|<head>.*?</head>', '', html, flags=re.S)))
        missing = [m for m in f['must'] if m not in html]
        if missing:
            raise SystemExit('tools/seo.py FACTS for %s are out of step with its page: %s' % (f['name'], missing))
    if any('RERA' in x for x in [re.sub(r'<head>.*?</head>|<script.*?</script>', '', pages['index.html'], flags=re.S)]):
        raise SystemExit('RERA belongs on the project pages, not on the home page')


# ---------- Markdown copies ----------
CONTACT = '''- Phone and WhatsApp: [%s](https://wa.me/%s)
- Email: %s
- Languages: English, Hindi, Telugu
- Based in: Hyderabad, Telangana, India''' % (PHONE_DISPLAY, PHONE, EMAIL)


def _project_md(key, towers):
    f = FACTS[key]
    o = ['# %s' % f['name'], '> ' + f['summary'], 'Page: %s/%s.html' % (SITE, f['file']), 'Project facts as published by the developer, starting prices as quoted by Sithara Properties, checked %s. Subject to availability and change.' % CHECKED,
         '## Key facts', '\n'.join('- %s: %s' % x for x in [('Developer', f['dev']), ('Location', f['place']), ('Status', f['status'])] + f['facts'])]
    if key == 'iconia':
        o += ['## Towers on offer', '| Tower | Status | Homes | Sizes | TG RERA |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s | %s |' % tuple(unescape(x) for x in t[:5]) for t in towers)]
    o += ['## Distance by road', '\n'.join('- %s: %d km' % (n, km(key, d)) for d, n in (('hitec', 'HITEC City'), ('gachi', 'Gachibowli'), ('fin', 'Financial District'), ('metro', 'Miyapur Metro'), ('air', 'RGI Airport')))]
    if f['near']:
        o[-1] += '\n- By time: ' + f['near']
    if key == 'iconia':
        o += ['## Floor plans', '| Home | Tower | Facing | Area (sq.ft.) | Plan |\n|---|---|---|---|---|\n' + '\n'.join('| %s BHK | %s | %s | %s | [image](%s/%s) |' % (p['bhk'], p['tower'], p['facing'], format(p['area'], ','), SITE, p['src']) for p in _iconia_plans())]
    elif key == 'vessella':
        o += ['## Villa layouts', '| Plot (sq.yd.) | Facing | Built-up (sq.ft.) | Plans |\n|---|---|---|---|\n' + '\n'.join('| %d | %s | %s | %s |' % (p['plot'], p['facing'], format(p['total'], ','), ', '.join('[%s](%s/%s)' % (v['label'], SITE, v['src']) for v in p['views'])) for p in load('woods_plans.json'))]
    else:
        o += ['## Floor plans', '\n'.join('- %s-facing villa, %s sq.ft.: %s' % (n, a, ', '.join('[%s](%s/%s)' % (t, SITE, big('ameya-plan-%s-%s' % (n.lower(), s))) for s, t in (('gf', 'ground floor'), ('ff', 'first floor'), ('sf', 'second floor')))) for n, a in (('East', '3,335'), ('West', '3,424')))]
    o += ['## Questions buyers ask', '\n\n'.join('### %s\n\n%s' % x for x in FAQ[key]), '## Book a visit', CONTACT]
    return '\n\n'.join(o) + '\n'


def _md(towers):
    link = lambda k: '- [%s](%s/%s.md): %s %s' % (FACTS[k]['name'], SITE, FACTS[k]['file'], FACTS[k]['summary'], 'Price on request.' if k == 'vessella' else dict(FACTS[k]['facts'])['Price'].split('*')[0] + ', extras apply.')
    projects = '\n'.join(link(k) for k in FACTS)
    oc = '- [Orange County, Miyapur](%s/orange-county-miyapur.md): sold out. Sizes, area guide and resale help.' % SITE
    m = {k: _project_md(k, towers) for k in FACTS}
    out = {FACTS[k]['file'] + '.md': v for k, v in m.items()}
    out['index.md'] = '''# Sithara Properties

> A Hyderabad real estate advisory for premium villas and apartments, led by Razak Shaik. Three projects in west Hyderabad are on offer: Ameya by Tattva, SMR Vinay Iconia and Vessella Woods.

Page: %s/

Sithara means star. We represent a small number of projects and stay with each buyer from the first visit to registration and handover.

## Projects

%s
%s

## How it works

1. Discover: tell us your budget, how you live and the commute that matters. We shortlist the homes that fit.
2. Invest: private site visits, side-by-side comparisons and every charge in writing.
3. Own: we coordinate booking, registration and handover with the developer.

## Contact

%s
''' % (SITE, projects, oc, CONTACT)
    out['projects.md'] = '''# Projects in Hyderabad represented by Sithara Properties

> Villas in Patancheru and Kondapur, and apartments in Kondapur, compared side by side.

Page: %s/projects.html

| Project | Location | Homes | Size | Status |
|---|---|---|---|---|
| [Ameya by Tattva](%s/ameya-by-tattva.md) | Patancheru | 4 BHK triplex villas | 3,335 to 3,424 sq.ft. | Now selling |
| [SMR Vinay Iconia](%s/smr-vinay-iconia.md) | Kondapur | 2, 3 and 4 BHK apartments | 1,360 to 3,550 sq.ft. | Now selling |
| [Vessella Woods](%s/vessella-woods.md) | Kondapur | 4 BHK villas | 3,243 to 4,467 sq.ft. | Ready to move |
| [Orange County](%s/orange-county-miyapur.md) | Miyapur | 2 and 3 BHK apartments | 1,210 to 1,470 sq.ft. | Sold out |

Sizes and configurations as published by the developers. Orange County sizes are from public listings.

## Contact

%s
''' % ((SITE,) * 5 + (CONTACT,))
    out['orange-county-miyapur.md'] = '''# Orange County, Miyapur

> Sold out. Every 2 and 3 BHK home here has an owner. Sithara Properties can help with resales in either direction.

Page: %s/orange-county-miyapur.html

- 2 BHK: 1,210 sq.ft.
- 3 BHK: 1,350, 1,370 and 1,470 sq.ft.
- Sizes as shown in public listings.

Miyapur is where Hyderabad Metro's Red Line begins, and National Highway 65 links the area to Kukatpally and Patancheru.

## Available nearby

- [SMR Vinay Iconia](%s/smr-vinay-iconia.md), Kondapur: about %d km from Miyapur Metro by road
- [Vessella Woods](%s/vessella-woods.md), Kondapur: about %d km from Miyapur Metro by road

## Contact

%s
''' % (SITE, SITE, km('iconia', 'metro'), SITE, km('vessella', 'metro'), CONTACT)
    out['about.md'] = '''# Razak Shaik and Sithara Properties

> Razak Shaik is the founder and principal advisor of Sithara Properties, a real estate advisory in Hyderabad.

Page: %s/about.html

- Master's degree in Dallas, Texas
- Formerly with Salesforce
- Experience in marketing and Indian real estate
- Speaks English, Hindi and Telugu

Sithara holds the mandate to sell every project it lists, so buyers deal with an authorised partner of the developer. It helps with villas, apartments, independent houses, investment advice, site visits, paperwork and registration, and with selling a home.

## Contact

%s
''' % (SITE, CONTACT)
    out['contact.md'] = '# Contact Sithara Properties\n\n> Book a private site visit in Hyderabad, or ask about a project.\n\nPage: %s/contact.html\n\n%s\n' % (SITE, CONTACT)
    out['llms.txt'] = '''# Sithara Properties

> Sithara Properties is a real estate advisory in Hyderabad, India, led by Razak Shaik. It sells villas and apartments in three projects in west Hyderabad: Ameya by Tattva (Patancheru), SMR Vinay Iconia (Kondapur) and Vessella Woods (Kondapur).

Prices are starting prices in Indian rupees and exclude taxes and other charges (1 Cr is 10 million). Project facts are as published by each developer and starting prices as quoted by Sithara Properties, checked %s. Availability changes, so please send buyers to the team for current prices: %s on phone or WhatsApp.

## Projects

%s
%s

## About

- [Compare all projects](%s/projects.md): location, homes, sizes and status side by side
- [Razak Shaik and the company](%s/about.md): who advises buyers, and how
- [Contact](%s/contact.md): phone, WhatsApp, email and languages

## Optional

- [Everything in one file](%s/llms-full.txt): all of the pages above
- [Photo gallery](%s/gallery.html): pictures of all three projects
''' % (CHECKED, PHONE_DISPLAY, projects, oc, *(SITE,) * 5)
    order = ['index', 'projects', 'ameya-by-tattva', 'smr-vinay-iconia', 'vessella-woods', 'orange-county-miyapur', 'about', 'contact']
    out['llms-full.txt'] = '\n---\n\n'.join(out[n + '.md'] for n in order)
    return out


# ---------- Writing ----------
SITEMAP = ['index.html', 'projects.html', 'ameya-by-tattva.html', 'smr-vinay-iconia.html', 'vessella-woods.html', 'about.html', 'gallery.html', 'contact.html', 'orange-county-miyapur.html', 'privacy-terms.html']


def tidy(path, html):
    """Small fixes applied to every page."""
    html = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="./%s"' % (m.group(1) or ''), html)
    for a, b in (('</span></span><span class="ln">', '</span></span> <span class="ln">'), ('</b><small>', '</b> <small>'), ('</b><span', '</b> <span'), ('</small><b', '</small> <b')):
        html = html.replace(a, b)
    # Cloudflare otherwise hides the address from readers without JavaScript
    html = re.sub(r'<a href="mailto:[^"]+">[^<]+</a>', lambda m: '<!--email_off-->%s<!--/email_off-->' % m.group(0), html)
    if path == '404.html':  # shown at any depth, so every address starts at the root
        html = html.replace('href="./', 'href="/')
        html = re.sub(r'((?:href|src)=")(?!https?:|[#/]|mailto:|tel:)', r'\1/', html)
        html = re.sub(r'(srcset="|, )assets/', r'\1/assets/', html)
    return html


def _images(html):
    seen = []
    for m in re.findall(r'(?:href|src)="(assets/[^"]+\.webp)"|srcset="([^"]+)"', html):
        s = m[0] or m[1].split(', ')[-1].split(' ')[0]
        stem = re.sub(r'-\d+\.webp$', '', s) if s.startswith('assets/img/') else s
        if re.search(r'emblem|sithara-logo|-m$', stem):
            continue
        seen.append((stem, s))
    best = {}
    for stem, s in seen:
        w = int((re.search(r'-(\d+)\.webp$', s) or [0, 0])[1]) if s.startswith('assets/img/') else 0
        if stem not in best or w > best[stem][0]:
            best[stem] = (w, s)
    return [s for _, s in best.values()]


def write(pages, towers):
    check(pages)
    store = os.path.join(HERE, 'data', 'lastmod.json')
    old = json.load(open(store)) if os.path.exists(store) else {}
    today, mod = datetime.date.today().isoformat(), {}
    for path in list(pages):
        html = tidy(path, pages[path])
        if path in SITEMAP:
            # a page counts as changed when its words, links or pictures change, not the shared styling
            core = re.sub(r'\?v=\d+', '', html[html.index('<main'):html.index('</main>')] + re.search(r'<title>.*?<link', html, re.S).group(0))
            h = hashlib.sha256(core.encode()).hexdigest()[:16]
            mod[path] = old[path] if old.get(path, {}).get('hash') == h else {'hash': h, 'date': today}
            html = html.replace('@@MOD@@', mod[path]['date'])
        pages[path] = html
        with open(os.path.join(DOCS, path), 'w', encoding='utf-8') as f:
            f.write(html)
    json.dump(mod, open(store, 'w'), indent=1)
    texts = _md(towers)
    texts['robots.txt'] = '# Everyone is welcome here, including search engines and AI assistants.\n# A short guide for language models: %s/llms.txt\nUser-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % (SITE, SITE)
    texts[INDEXNOW_KEY + '.txt'] = INDEXNOW_KEY
    texts['.nojekyll'] = ''
    texts['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n%s</urlset>\n' % ''.join(
        '  <url><loc>%s/%s</loc><lastmod>%s</lastmod>%s</url>\n' % (SITE, '' if p == 'index.html' else p, mod[p]['date'], ''.join('<image:image><image:loc>%s/%s</image:loc></image:image>' % (SITE, s) for s in _images(pages[p][pages[p].index('<main'):pages[p].index('</main>')]))) for p in SITEMAP)
    for name, text in texts.items():
        with open(os.path.join(DOCS, name), 'w', encoding='utf-8') as f:
            f.write(text)
