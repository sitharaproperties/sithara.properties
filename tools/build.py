#!/usr/bin/env python3
"""Generates the static site in docs/ (served by GitHub Pages at sithara.properties).

Edit the page content below or the shared pieces in parts.py, then run:
    python3 tools/build.py
No dependencies beyond Python 3. Images live in docs/assets/img as <name>-<width>.webp.
"""
import os, json
from parts import *  # noqa
from ux import *  # noqa
import seo

OUT = DOCS
pages = {}


def page(path, html):
    pages[path] = html


def hero_preload(desk, mob=None):
    v = variants(desk)
    pre = [('assets/img/' + v[0][1], ', '.join('assets/img/%s %dw' % (f, w) for w, f in v), '100vw', '(min-width: 761px)' if mob else None)]
    if mob:
        m = variants(mob)
        pre.append(('assets/img/' + m[0][1], ', '.join('assets/img/%s %dw' % (f, w) for w, f in m), '100vw', '(max-width: 760px)'))
    return pre


def hero_pic(desk, mob, alt):
    if not mob:
        return img(desk, alt, '100vw', eager=True)
    m = variants(mob)
    return '<picture><source media="(max-width: 760px)" srcset="%s" sizes="100vw">%s</picture>' % (
        ', '.join('assets/img/%s %dw' % (f, w) for w, f in m), img(desk, alt, '100vw', eager=True))


# =====================================================================
# Project data
# =====================================================================
P = {
    'ameya': dict(file='ameya-by-tattva.html', name='Ameya by Tattva', loc='Sansa County, Patancheru', dev='Tattva Developers',
                  kind='4 BHK triplex villas', tags=['116 villas', '11.98 acres', '3,335 to 3,424 sq.ft.', 'From ₹2.09 Cr*'],
                  blurb='A gated community of just 116 triplex villas inside Sansa County, Hyderabad\'s first and largest integrated township. Jacaranda-lined avenues, a 21,800+ sq.ft. clubhouse and a 2,100 sq.yd. central park.'),
    'iconia': dict(file='smr-vinay-iconia.html', name='SMR Vinay Iconia', loc='Kondapur, near Gachibowli', dev='SMR Holdings',
                   kind='2, 3 & 4 BHK residences', tags=['22 acres', '11 towers', '1,360 to 3,550 sq.ft.', 'From ₹1.23 Cr*'],
                   blurb='Eleven towers of up to 35 storeys on 22 acres beside the IT hub, with two clubhouses, a cricket ground and a temple. Some towers are ready now, and the newest are still rising.'),
    'vessella': dict(file='vessella-woods.html', name='Vessella Woods', loc='Kondapur', dev='Vessella Group',
                     kind='Luxury 4 BHK villas', tags=['82 villas', '9.1 acres', '3,243 to 4,467 sq.ft.', 'Ready to move'],
                     blurb='Finished villas on 228 to 340 sq.yd. plots around a central park, with a clubhouse already in use. Walk through before you decide, minutes from Gachibowli and HITEC City.'),
    'orange': dict(file='orange-county-miyapur.html', name='Orange County', loc='Miyapur', dev=None, kind='Residences', tags=['Sold out'],
                   blurb='Every home at Orange County, Miyapur has found its owner. Thank you to the families who trusted us.'),
}


def proj_row(key, n, media, rev=False, badge=None, cta='Explore the project'):
    p = P[key]
    tags = ''.join('<span class="tag">%s</span>' % t for t in p['tags'])
    b = '<span class="badge%s">%s</span>' % (' live' if badge == 'Now selling' else '', badge) if badge else ''
    return '''<article class="proj%s">
  <a class="pmedia" href="%s" aria-label="%s">%s%s</a>
  <div class="pinfo" data-r data-d="1">
    <span class="pnum">%s</span>
    <h3>%s</h3>
    <div class="loc">%s%s</div>
    <p class="lead">%s</p>
    <div class="tags">%s</div>
    <a class="link" href="%s">%s <span>→</span></a>
  </div>
</article>''' % (' rev' if rev else '', p['file'], p['name'], b, media, n, p['name'], p['loc'], (' · by ' + p['dev']) if p['dev'] else '', p['blurb'], tags, p['file'], cta)


def mosaic(project, items, classes):
    return ''.join('<a href="%s" data-lb data-cap="%s" class="%s">%s</a>' % (big(n), c, cls, img(n, project + ': ' + c, '(max-width:760px) 50vw, 40vw')) for (n, c), cls in zip(items, classes))


def photo(name, alt):
    return '<div class="frame reveal-img px">%s</div>' % img(name, alt, '(max-width:860px) 100vw, 60vw')


def all_projects():
    return (proj_row('ameya', 'The Garden', photo('ameya-street', 'Jacaranda-lined avenue of triplex villas at Ameya by Tattva'), badge='Now selling')
            + proj_row('iconia', 'The Skyline', photo('iconia-night', 'The towers of SMR Vinay Iconia at night'), rev=True, badge='Now selling')
            + proj_row('vessella', 'The Woods', photo('vessella-sunset', 'A Vessella Woods villa at sunset'), badge='Ready to move')
            + proj_row('orange', 'Sold out', '<div class="frame art" role="img" aria-label="Illustration of Orange County, Miyapur">%s</div>' % tower_svg(), rev=True, badge='Sold out', cta='See the homes'))


# =====================================================================
# Home
# =====================================================================
page('index.html', head(
    'Villas & Apartments in West Hyderabad | Sithara Properties',
    'Villas and apartments for sale in Kondapur and Patancheru. See Ameya by Tattva, SMR Vinay Iconia and Vessella Woods with one trusted Hyderabad advisor.',
    'index.html', 'og-home.jpg', None, hero_preload('ameya-street', 'ameya-street-m'), 'Jacaranda-lined avenue at Ameya by Tattva, presented by Sithara Properties', extra={'about': {'@id': SITE + '/#org'}})
    + header('index.html') + '''<main id="main">
%(hero)s

<section class="means">
  <div class="wrap">%(star)s
    <p data-light>Sithara means <span class="gold it">star.</span> For as long as people have travelled, a star is how they found their way home.</p>
    <p class="by" data-r>That is the job we gave ourselves. We represent a handful of homes, we know each one down to the facing of the kitchen, and we walk with you until the key is in your hand.</p>
  </div>
</section>

<section class="sec" id="projects" style="padding-top:0">
  <div class="wrap">
    <div class="head"><h2 class="h2" data-r>Choose your <span class="gold it">view.</span></h2></div>
    %(stack)s
    <div class="sold"><p style="margin:0"><b>Orange County, Miyapur</b>Every home has found its family.</p><a class="link" href="orange-county-miyapur.html">See the story <span>→</span></a></div>
    <p class="note" style="margin-top:18px;color:#8d8574">*Starting prices, subject to availability. Facing premium, amenities, GST, registration and other charges are extra.</p>
  </div>
</section>

%(finder)s

%(commute)s

<section class="sec" id="razak">
  <div class="wrap founder">
    <div class="portrait" data-r="zoom">
      <span class="mono gold">RS</span>
      <div class="plate"><b>Razak Shaik</b><small>Founder &amp; Principal Advisor</small></div>
    </div>
    <div>
      <span class="eyebrow" data-r>The person behind Sithara</span>
      <h2 class="h2" style="margin:22px 0 10px" data-r data-d="1">Global discipline.<br><span class="gold it">Hyderabad roots.</span></h2>
      <p class="quote" data-r data-d="2">Buying a home is the biggest decision most families make. Our job is to make it the clearest one.</p>
      <p class="lead" data-r data-d="3">Razak Shaik earned his Master's degree in Dallas, Texas and built his career at Salesforce, the global leader in customer relationship software. He brings that same rigour to Hyderabad real estate, backed by years of experience in marketing and property in India.</p>
      <ul class="creds" data-r data-d="4">
        <li>%(ic_edu)s<div><b>Master's, Dallas</b><span>US-educated in business and technology</span></div></li>
        <li>%(ic_cloud)s<div><b>Ex-Salesforce</b><span>World-class client service, by habit</span></div></li>
        <li>%(ic_key)s<div><b>One advisor</b><span>From the first visit to the final key</span></div></li>
        <li>%(ic_chat)s<div><b>Your language</b><span>English, Hindi or Telugu</span></div></li>
      </ul>
      <a class="link" href="about.html" data-r>Read Razak's story <span>→</span></a>
    </div>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>How we work</span><h2 class="h2" data-r data-d="1">Discover. Invest. <span class="it" style="color:var(--gold-d)">Own.</span></h2></div>
    <div class="steps">
      <div class="step" data-r><span class="k">01</span><h3>Discover</h3><p>Tell us how you live, your budget and the commute that matters. We shortlist the homes that genuinely fit, with honest pros and cons.</p></div>
      <div class="step" data-r data-d="1"><span class="k">02</span><h3>Invest</h3><p>Private site visits, side-by-side comparisons and every charge laid out in writing, at your pace.</p></div>
      <div class="step" data-r data-d="2"><span class="k">03</span><h3>Own</h3><p>From booking to registration and handover, we coordinate with the developer until the keys are in your hand.</p></div>
    </div>
  </div>
</section>

%(enq)s
</main>
''' % dict(hero=hero_worlds(), star=STAR, stack=stack(), finder=finder(), commute=commute(),
           enq=enquiry('Garden, skyline or woods? <span class="gold it">Come and stand in it.</span>', 'Pick a day and Razak will meet you there. Prefer to talk first? Call <a class="gold" href="tel:+%s">%s</a>.' % (PHONE, PHONE_DISPLAY), None, 'vessella-sunset'),
           ic_edu=icon('edu'), ic_cloud=icon('cloud'), ic_key=icon('key'), ic_chat=icon('chat'))
    + footer() + '')

# =====================================================================
# Projects index
# =====================================================================
cmp_rows = [
    ('ameya', 'Patancheru (Sansa County)', '4 BHK triplex villas', '3,335 to 3,424 sq.ft.', 'Now selling'),
    ('iconia', 'Kondapur', '2, 3 & 4 BHK apartments', '1,360 to 3,550 sq.ft.', 'Now selling'),
    ('vessella', 'Kondapur', '4 BHK villas', '3,243 to 4,467 sq.ft.', 'Ready to move'),
    ('orange', 'Miyapur', '2 & 3 BHK apartments', '1,210 to 1,470 sq.ft.', 'Sold out'),
]
cmp = ''.join('<tr><td><a href="%s"><b style="font:500 21px var(--serif)">%s</b></a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (P[k]['file'], P[k]['name'], a, b, c or '—', s) for k, a, b, c, s in cmp_rows)
items_ld = {'@type': 'ItemList', 'name': 'Projects represented by Sithara Properties', 'itemListElement': [
    {'@type': 'ListItem', 'position': i + 1, 'url': SITE + '/' + P[k]['file'], 'name': P[k]['name']} for i, k in enumerate(['ameya', 'iconia', 'vessella', 'orange'])]}
page('projects.html', head('Villas & Flats for Sale in Hyderabad | Sithara Properties',
                           'Compare villas in Patancheru and Kondapur with apartments in Kondapur: Ameya by Tattva, SMR Vinay Iconia and Vessella Woods, by size, status and location.',
                           'projects.html', 'og-home.jpg', [items_ld, breadcrumb_ld([('projects.html', 'Projects')])], kind='CollectionPage')
     + header('projects.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Our projects</span>
    <h1 class="h1 lines" style="margin-top:22px"><span class="ln"><span>The collection,</span></span><span class="ln"><span class="gold it">in full.</span></span></h1>
    <p class="lead fade-up d2" style="margin-top:24px">A garden, a skyline and the woods. Three homes to choose from, and one that has sold out.</p>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">%s</div>
</section>
<section class="sec light ivory">
  <div class="wrap">
    <div class="head"><span class="eyebrow" data-r>At a glance</span><h2 class="h2" data-r data-d="1">Compare side by side</h2></div>
    <div style="overflow-x:auto" data-r data-d="2"><table class="times" style="min-width:760px">
      <thead><tr><th>Project</th><th>Location</th><th>Homes</th><th>Size</th><th>Status</th></tr></thead>
      <tbody>%s</tbody></table></div>
    <p class="note" style="margin-top:18px">Sizes and configurations as published by the developers. Subject to availability.</p>
  </div>
</section>
%s
</main>
''' % (crumbs([(None, 'Projects')]), all_projects(), cmp, enquiry('Not sure which one fits?', 'Tell us your budget and what matters most, and we will give you an honest recommendation across all our projects.'))
     + footer())

# =====================================================================
# Ameya by Tattva
# =====================================================================
master = ['Entry / exit', 'Children\'s waiting area', 'Gateway', 'Grand walk', 'Swimming pool', 'Kids\' pool', 'Planters', 'Banquet lawn', 'Cricket net', 'Outdoor gym', 'Trim trail', 'Pickleball court', 'Seating',
          'Basketball half-court', 'Gazebo', 'Yoga lawn', 'Zen garden', 'Wellness zone', 'Sensory walk', 'Amphitheatre', 'Children\'s play area', 'Sand pit', 'Great lawn', 'Nature walk', 'Tree park']
club = [('club', 'Entrance lobby & reception'), ('pool', 'Swimming pool'), ('gym', 'Gym'), ('spa', 'Spa'), ('yoga', 'Yoga deck'), ('court', 'Badminton courts'), ('banquet', 'Banquet hall'), ('games', 'Indoor games'),
        ('cafe', 'Café'), ('spa', 'Salon'), ('kids', 'Crèche'), ('store', 'Convenience store'), ('work', 'Office'), ('pool', 'Kids\' pool'), ('court', 'Pickleball court')]
conn = [('Schools & colleges', [('Vignan School', '4 min'), ('TRR Medical College', '5 min'), ('Silver Oaks International School', '15 min'), ('Bhashyam Blooms School', '15 min'), ('Origin International School', '15 min'), ('Ellenki College of Engineering', '20 min'), ('DPS School', '23 min'), ('Prism International School', '29 min'), ('Gaudium International School', '32 min')]),
        ('Hospitals', [('Medistar Hospital', '5 min'), ('TRR Medical College hospital', '5 min')]),
        ('Connectivity', [('ORR Exit 3, Patancheru', '15 min'), ('ORR Exit 4, Sulthanpur', '16 min'), ('Patancheru bus terminus', '20 min'), ('Proposed Patancheru metro station', '25 min'), ('ICRISAT', '28 min'), ('RGI Airport', '60 min')]),
        ('Work & shopping', [('Value Hyper Market', '20 min'), ('Financial District', '40 min'), ('Bachupally', '40 min'), ('Gachibowli', '45 min')])]
specs = [
    ('Structure', ['RCC framed structure', 'Solid or hollow concrete blocks, or fly-ash bricks, for non-structural walls']),
    ('Flooring', ['Superior-quality vitrified tiles in bedrooms, living, dining, kitchen, family lounge, study and home theatre', 'Anti-skid vitrified or ceramic tiles in bathrooms, utility and sit-out areas', 'Granite or vitrified staircase', 'Cement tile or concrete flooring in car parking', 'Bathroom walls clad in vitrified or ceramic tiles up to lintel height']),
    ('Walls & finishes', ['Internal walls and ceilings: smooth putty with two coats of acrylic emulsion', 'External walls: textured or smooth finish with two coats of exterior emulsion']),
    ('Doors & windows', ['Main door: engineered wood frame and shutter with melamine polish', 'Internal doors: hardwood frame with laminate shutter', 'uPVC window system with clear glass and mosquito mesh track', 'MS or glass balcony railing, SS railing on internal staircase']),
    ('Electrical', ['3-phase power supply with dual meter for each villa', 'Concealed copper wiring and modular switches', 'Split AC provision in living room and all bedrooms', 'EV charging point', '100% DG power backup', 'Provision for solar power', 'Space and conduit provision for an indoor hydraulic lift']),
    ('Bathrooms & kitchen', ['EWC, CP fittings and wall-mounted wash basin', 'Single-lever wall mixer and shower', 'Geyser provision in all bathrooms', 'Five kitchen power points for chimney, refrigerator, microwave, mixer and purifier']),
    ('Water & safety', ['Water treatment plant for borewell supply', 'Hydro-pneumatic water supply across the project', 'Sewage treatment plant with treated water reused for landscaping and flushing', 'Rainwater harvesting', 'CCTV at the main entry and exit']),
]
ameya_ld = {'@type': 'GatedResidenceCommunity', '@id': SITE + '/ameya-by-tattva.html#project', 'name': 'Ameya by Tattva',
            'description': '116 exclusive 4 BHK triplex villas on 11.98 acres inside Sansa County integrated township, Patancheru, Hyderabad. TS RERA P01100011014.',
            'url': SITE + '/ameya-by-tattva.html', 'image': [SITE + '/' + big('ameya-street'), SITE + '/' + big('ameya-gate'), SITE + '/' + big('ameya-aerial')],
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Sansa County', 'addressLocality': 'Patancheru, Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
            'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for _, n in club[:8]],
            'containedInPlace': {'@type': 'Place', 'name': 'Sansa County integrated township'}}
gallery_items = [('ameya-gate', 'The Ameya gateway'), ('ameya-street', 'Jacaranda avenue'), ('ameya-villa-east', 'East-facing villa'), ('ameya-villa-west', 'West-facing villa'), ('ameya-clubhouse', 'The clubhouse'),
                 ('ameya-pool', 'Pool deck'), ('ameya-kids', 'Children\'s play area'), ('ameya-gym', 'Gym'), ('ameya-yoga', 'Yoga studio'), ('ameya-pickleball', 'Pickleball court'), ('ameya-banquet', 'Banquet hall'), ('ameya-aerial', 'Aerial view')]


def plan_panel(pid, facing, rows, total, imgs, hidden):
    tr = ''.join('<tr><td>%s</td><td>%s sq.ft.</td></tr>' % r for r in rows)
    figs = ''.join('<figure><a href="%s" data-lb data-cap="%s facing villa, %s">%s</a><figcaption>%s</figcaption></figure>' % (big(n), facing, c, img(n, '%s-facing villa %s floor plan' % (facing, c), '(max-width:860px) 100vw, 60vw'), c) for n, c in imgs)
    return '''<div class="panel" role="tabpanel" id="%s" aria-labelledby="t-%s"%s>
  <div class="plans" data-gallery>
    <div class="plan-imgs">%s</div>
    <div class="area"><span class="eyebrow">%s-facing villa · 267 sq.yd.</span><h3 class="h3" style="margin-top:18px;color:var(--dark-text)">Area statement</h3>
      <table>%s<tr class="tot"><td>Total built-up area</td><td>%s sq.ft.</td></tr></table>
      <a class="btn sm" href="%s" target="_blank" rel="noopener">Get detailed plans <span class="arr">→</span></a></div>
  </div>
</div>''' % (pid, pid, ' hidden' if hidden else '', figs, facing, tr, total, wa('Hello Sithara Properties, please share the detailed %s-facing floor plans for Ameya by Tattva.' % facing.lower()))


page('ameya-by-tattva.html', head('Ameya by Tattva: 4 BHK Villas in Patancheru from ₹2.09 Cr*',
                                  '116 triplex villas on 267 sq.yd. plots in Sansa County, Patancheru. See floor plans, price, clubhouse, drive times and TS RERA P01100011014.',
                                  'ameya-by-tattva.html', 'og-ameya.jpg', seo.project_ld('ameya', ameya_ld, [('Ameya by Tattva', 'P01100011014')], gallery_items) + [breadcrumb_ld([('projects.html', 'Projects'), ('ameya-by-tattva.html', 'Ameya by Tattva')])],
                                  hero_preload('ameya-gate', 'ameya-gate-m'), 'The Ameya by Tattva gateway at sunset',
                                  kind='RealEstateListing', extra={'mainEntity': {'@id': SITE + '/ameya-by-tattva.html#project'}, 'offers': {'@type': 'AggregateOffer', 'lowPrice': 20900000, 'priceCurrency': 'INR', 'offerCount': 116, 'offeredBy': {'@id': SITE + '/#org'}, 'description': 'Starting price. Facing premium, amenities, GST and other charges are extra.'}})
     + header('projects.html', project='Ameya by Tattva') + '''<main id="main">
<section class="hero sub">
  <div class="bg">%(hero)s</div>
  <div class="wrap">
    %(crumbs)s
    <h1 class="h1 lines"><span class="h1n fade-up">Ameya by Tattva, Patancheru</span> <span class="ln"><span>The garden</span></span><span class="ln"><span class="gold it">within the grove.</span></span></h1>
    <p class="lead fade-up d2">116 exclusive 4 BHK triplex villas, set inside Hyderabad's first and largest integrated township.</p>
    <div class="btns fade-up d3"><a class="btn" href="#enquire">Book a private visit <span class="arr">→</span></a><a class="btn ghost" href="#plans">See floor plans</a></div>
  </div>
</section>
%(chap)s

<section class="sec tight dark2">
  <div class="wrap">
    <div class="stats s6">
      <div class="s"><b data-count="11.98">11.98</b><small>Acres</small></div>
      <div class="s"><b data-count="116">116</b><small>Exclusive villas</small></div>
      <div class="s"><b data-count="267">267</b><small>Sq.yd. plots onwards</small></div>
      <div class="s"><b>G+2</b><small>4 BHK triplex</small></div>
      <div class="s"><b data-count="21800">21,800</b><small>Sq.ft. clubhouse</small></div>
      <div class="s"><b data-count="2100">2,100</b><small>Sq.yd. central park</small></div>
    </div>
  </div>
</section>

<section class="sec" id="overview">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>The address</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">A gentle pause from <span class="gold it">the rush of life.</span></h2>
      <p class="lead" data-r data-d="2">A world in itself, like a forest that holds its own sky, its own silence, its own seasons. Ameya sits within the larger Sansa County township, yet remains serenely apart: a community where nature draws the boundaries and life flourishes on its own unhurried terms.</p>
      <p class="lead" data-r data-d="3">Each villa stands on its own plot of 267 sq.yd. or more, with three floors of living space, private terraces and parking at your door.</p>
      <dl class="facts" style="margin-top:34px" data-r data-d="4">
        <div><dt>Developer</dt><dd>Tattva Developers</dd></div><div><dt>Homes</dt><dd>4 BHK triplex villas</dd></div>
        <div><dt>Built-up</dt><dd>3,335 to 3,424 sq.ft.</dd></div><div><dt>TS RERA</dt><dd>P01100011014</dd></div>
        <div><dt>Approval</dt><dd>HMDA approved</dd></div><div><dt>Starting at</dt><dd>₹2.09 Cr*</dd></div>
      </dl>
    </div>
    <div class="frame r45 reveal-img px outline">%(villa)s</div>
  </div>
</section>

<section class="sec" style="padding:0"><div class="frame px" style="height:clamp(380px,72vh,800px)">%(aerial)s<div class="cap">Ameya · aerial view, artistic impression</div></div></section>

<section class="sec light ivory" id="masterplan">
  <div class="wrap split rev" style="align-items:start">
    <div>
      <span class="eyebrow" data-r>Master plan</span>
      <h2 class="h2" style="margin:22px 0 22px" data-r data-d="1">Draped in a thousand <span class="it" style="color:var(--gold-d)">shades of green.</span></h2>
      <p class="lead" data-r data-d="2">A 2,100 sq.yd. central park with a great lawn, zen garden, nature walk and tree park sits at the heart of the community, surrounded by 25 outdoor amenities.</p>
      <ol class="dlist" style="margin-top:28px" data-r data-d="3">%(legend)s</ol>
    </div>
    <div data-gallery data-r="zoom"><a href="%(mp_big)s" data-lb data-cap="Ameya master plan" class="frame" style="display:block;background:#e9ecdf;cursor:zoom-in">%(mp)s</a><p class="note" style="margin-top:12px">Tap to enlarge. Master plan as per the developer's brochure.</p></div>
  </div>
</section>

<section class="sec light" id="plans">
  <div class="wrap">
    <div class="head"><span class="eyebrow" data-r>Floor plans</span><h2 class="h2" data-r data-d="1">East, where dawn unfolds. <span class="it" style="color:var(--gold-d)">West, where serenity lies.</span></h2></div>
    <div class="tabs" role="tablist" aria-label="Villa facing" data-r>
      <button role="tab" id="t-east" aria-controls="east" aria-selected="true">East-facing · 3,335 sq.ft.</button>
      <button role="tab" id="t-west" aria-controls="west" aria-selected="false">West-facing · 3,424 sq.ft.</button>
    </div>
    %(east)s
    %(west)s
  </div>
</section>

<section class="sec" id="clubhouse">
  <div class="wrap">
    <div class="split" style="align-items:end;margin-bottom:clamp(40px,5vw,70px)">
      <div><span class="eyebrow" data-r>The clubhouse</span><h2 class="h2" style="margin-top:22px" data-r data-d="1">An intimate escape for <span class="gold it">unwinding and gathering.</span></h2></div>
      <p class="lead" data-r data-d="2">Over 21,800 sq.ft. of clubhouse space plus outdoor courts, pools and parkland, where function combines with aesthetics to bring you to a state of permanent zen.</p>
    </div>
    <div class="grid g3" style="margin-bottom:clamp(30px,4vw,56px)">
      <div class="frame r45 reveal-img">%(clubimg)s<div class="cap">Clubhouse</div></div>
      <div class="frame r45 reveal-img" style="transition-delay:.15s">%(yoga)s<div class="cap">Yoga studio</div></div>
      <div class="frame r45 reveal-img" style="transition-delay:.3s">%(gym)s<div class="cap">Gym</div></div>
    </div>
    <div class="amen dark-amen" data-r>%(club)s</div>
  </div>
</section>

<section class="sec dark2" id="gallery">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>Gallery</span><h2 class="h2" data-r data-d="1">Life at <span class="gold it">Ameya</span></h2></div>
    <div class="mosaic" data-gallery>%(mosaic)s</div>
    <p class="note center" style="margin-top:18px">All images are artistic impressions from the developer's brochure.</p>
  </div>
</section>

<section class="sec light ivory" id="location">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div>
        <span class="eyebrow" data-r>Location</span>
        <h2 class="h2" style="margin:22px 0 22px" data-r data-d="1">Nature at heart. <span class="it" style="color:var(--gold-d)">Convenience all around.</span></h2>
        <p class="lead" data-r data-d="2">Set amid nature's calm in Sansa County, Patancheru, with the city never too far away. The township itself brings a convention centre, schools, a sports centre, a temple, a market and a shopping centre close to home.</p>
        <div data-gallery data-r data-d="3" style="margin-top:30px"><a href="%(loc_big)s" data-lb data-cap="Ameya location map (not to scale)" class="frame r32" style="display:block;cursor:zoom-in;background:#fff">%(locimg)s</a></div>
        <p class="note" style="margin-top:12px">Travel times as per Google Maps. Map not to scale.</p>
      </div>
      <div data-r data-d="2">%(conn)s</div>
    </div>
  </div>
</section>

<section class="sec light" id="specs">
  <div class="wrap split" style="align-items:start">
    <div><span class="eyebrow" data-r>Specifications</span><h2 class="h2" style="margin:22px 0 22px" data-r data-d="1">A symphony <span class="it" style="color:var(--gold-d)">of perfection.</span></h2>
      <p class="lead" data-r data-d="2">Quality you can see and quality you can't, from the RCC frame to EV charging and full power backup.</p>
      <div class="price" style="margin-top:34px;border-color:var(--line-d);background:linear-gradient(145deg,rgba(201,164,92,.14),rgba(201,164,92,0) 60%%)" data-r data-d="3">
        <small style="color:var(--gold-d)">Starting from</small><b style="color:var(--dark-text)">₹2.09 Cr<span style="font-size:.4em">*</span></b>
        <p style="color:#5d5646">Base rate ₹6,250 per sq.ft. *Facing premium, amenities and clubhouse charges, GST, legal, corpus and maintenance are extra.</p>
      </div>
    </div>
    <div class="acc" data-r data-d="2">%(specs)s</div>
  </div>
</section>

%(faq)s
%(recap)s
%(enq)s
%(next)s
</main>
%(abar)s
''' % dict(hero=hero_pic('ameya-gate', 'ameya-gate-m', 'The Ameya by Tattva gateway at sunset'),
           crumbs=crumbs([('projects.html', 'Projects'), (None, 'Ameya by Tattva')]),
           villa=img('ameya-villa-west', 'West-facing 4 BHK triplex villa at Ameya', '(max-width:960px) 100vw, 45vw'),
           aerial=img('ameya-aerial', 'Aerial view of Ameya by Tattva', '100vw'),
           legend=''.join('<li><i>%02d</i>%s</li>' % (i + 1, t) for i, t in enumerate(master)),
           mp=img('ameya-masterplan', 'Ameya by Tattva master plan', '(max-width:960px) 100vw, 45vw'), mp_big=big('ameya-masterplan'),
           east=plan_panel('east', 'East', [('Ground floor', '1,330'), ('First floor', '1,330'), ('Second floor', '675')], '3,335',
                           [('ameya-plan-east-gf', 'Ground floor'), ('ameya-plan-east-ff', 'First floor'), ('ameya-plan-east-sf', 'Second floor')], False),
           west=plan_panel('west', 'West', [('Ground floor', '1,307'), ('First floor', '1,307'), ('Second floor', '810')], '3,424',
                           [('ameya-plan-west-gf', 'Ground floor'), ('ameya-plan-west-ff', 'First floor'), ('ameya-plan-west-sf', 'Second floor')], True),
           clubimg=img('ameya-clubhouse', 'The Ameya clubhouse at dusk', '(max-width:600px) 100vw, 33vw'),
           yoga=img('ameya-yoga', 'Yoga studio in the clubhouse', '(max-width:600px) 100vw, 33vw', cls='', attrs='style="object-position:30% 50%"'),
           gym=img('ameya-gym', 'Clubhouse gym', '(max-width:600px) 100vw, 33vw'),
           club=''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in club) + '<div>%s<span>Central park &amp; zen garden</span></div>' % icon('park'),
           mosaic=''.join('<a href="%s" data-lb data-cap="%s" class="%s">%s</a>' % (big(n), c, cls, img(n, c, '(max-width:760px) 50vw, 40vw'))
                          for (n, c), cls in zip(gallery_items[:8], ['m-a wide', 'm-b', 'm-c', 'm-d', 'm-e', 'm-f wide', 'm-g', 'm-h wide'])),
           locimg=img('ameya-location', 'Location map of Ameya by Tattva', '(max-width:960px) 100vw, 45vw'), loc_big=big('ameya-location'),
           conn=''.join('<h3 class="tg">%s</h3><table class="times">%s</table>' % (g, ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows)) for g, rows in conn),
           specs=''.join('<details%s><summary>%s</summary><div class="body"><ul>%s</ul></div></details>' % (' open' if i == 0 else '', t, ''.join('<li>%s</li>' % x for x in xs)) for i, (t, xs) in enumerate(specs)),
           chap=chapters('The Garden', [('overview', 'Overview'), ('masterplan', 'Master plan'), ('plans', 'Floor plans'), ('clubhouse', 'Clubhouse'), ('gallery', 'Gallery'), ('location', 'Location'), ('specs', 'Specifications'), ('questions', 'Questions')], 'Ameya by Tattva'),
           faq=seo.faq_section('ameya'), recap=recap('Ameya in <span class="gold it">one breath.</span>', [('116', 'families, and one great park'), ('267', 'sq.yd. of your own land, or more'), ('₹2.09<small> Cr*</small>', 'is where prices start')]),
           enq=enquiry('Visit Ameya with us', None, 'Ameya by Tattva', 'ameya-gate'), next=next_up('iconia'), abar=abar('Ameya by Tattva'))
     + footer())

# =====================================================================
# SMR Vinay Iconia
# =====================================================================
TOWERS = [  # as published by SMR Holdings
    ('Stanley', 'Ready to move in', '2 &amp; 3 BHK', '1,400 to 2,530 sq.ft.', 'P02400000069', 62),
    ('Hamilton', 'Ready for handover', '2 &amp; 3 BHK', '1,435 to 2,435 sq.ft.', 'P02400000195', 74),
    ('Logan', 'Ready for handover', '2 &amp; 3 BHK', '1,360 to 2,125 sq.ft.', 'P02400000195', 68),
    ('Shivalik', 'Under construction', '2, 3 &amp; 4 BHK', '1,470 to 2,935 sq.ft.', 'P02400002207', 80),
    ('Everest', 'Under construction', '4 BHK + maid room', '3,225 to 3,550 sq.ft.', 'P02400002272', 90),
]
_status = {t[0]: (t[1], t[4]) for t in TOWERS}


def tower_card(t):
    n, st, homes, sizes, rera, h = t
    lines = ''.join('<path d="M%d 6V200"/>' % x for x in range(20, 100, 13)) + ''.join('<path d="M20 %dH98"/>' % y for y in range(6, 200, 14))
    return '<div class="tower"><h3>%s</h3><p class="st">%s</p><p>%s<br>%s</p><p class="rr">TG RERA %s</p><svg style="--h:%d%%" viewBox="0 0 118 200" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><g class="draw" fill="none" stroke="#c9a45c" stroke-width=".7">%s</g></svg></div>' % (n, st, homes, sizes, rera, h * .62, lines)


def iconia_groups():
    out = []
    for lab, keys in [('2 BHK', ('2', '2.5')), ('3 BHK', ('3',)), ('4 BHK', ('4',))]:
        items = []
        for p in sorted((p for p in load('iconia_plans.json') if p['bhk'] in keys), key=lambda p: (p['area'], p['tower'], p['type'])):
            a = '{:,}'.format(p['area'])
            rows = [['Tower', p['tower']], ['Facing', p['facing']], ['Area', a + ' sq.ft.']] + ([['Type', p['type']]] if p['type'] else []) + [['Status', _status[p['tower']][0]]]
            items.append(dict(label=a, sub='%s, %s' % (p['tower'], p['facing'].lower()), title='%s BHK, %s sq.ft.' % (p['bhk'], a), rows=rows, views=[dict(label='Plan', src=p['src'])]))
        out.append(dict(label=lab, items=items))
    return out


def dist_table(rows):
    return ''.join('<h3 class="tg">%s</h3><table class="times dist">%s</table>' % (g, ''.join('<tr><td>%s</td><td>%s <small>km</small></td></tr>' % r for r in rs)) for g, rs in rows)


def spec_acc(specs):
    return ''.join('<details%s><summary>%s</summary><div class="body"><ul>%s</ul></div></details>' % (' open' if i == 0 else '', t, ''.join('<li>%s</li>' % x for x in xs)) for i, (t, xs) in enumerate(specs))


iconia_specs = [
    ('Structure', ['RCC framed structure designed for wind and seismic loads', 'RCC shear walls, 6 inch and 4 inch', 'No common walls between homes']),
    ('Flooring', ['800 x 800 mm vitrified tiles in living and dining', '600 x 600 mm vitrified tiles in bedrooms and kitchen', 'Acid-resistant, anti-skid ceramic tiles in toilets, balconies and utility', 'Granite or vitrified tiles in corridors, staircases and lift lobbies']),
    ('Doors &amp; windows', ['Main door: teak wood frame with a panelled shutter, melamine polish and designer hardware', 'Internal doors: teak wood frame with flush or moulded shutters', 'Powder-coated aluminium or uPVC sliding windows with safety grills']),
    ('Kitchen &amp; bathrooms', ['Black granite kitchen platform with stainless steel sink', 'Centralised piped gas with prepaid meters', 'CP and sanitary fittings from Jaquar, Kohler or equivalent', 'Geyser provision in every bathroom']),
    ('Electrical &amp; data', ['Three-phase supply with individual meters', 'Concealed copper wiring and modular switches', 'AC, TV and internet points in the hall and all bedrooms', 'Intercom linking every home to security']),
    ('Lifts, water &amp; safety', ['High-speed passenger lifts with rescue device, plus a service lift in each tower', 'Water softening plant', 'Sewage treatment, with treated water reused for landscaping and flushing', 'CCTV, fire-fighting systems and 24-hour security']),
]
ic_amen = [('cricket', 'Cricket ground'), ('pool', 'Swimming pool'), ('pool', 'Hygienic pool'), ('court', 'Tennis court'), ('court', 'Indoor badminton'), ('games', 'Snooker'), ('gym', 'Gymnasium'), ('run', 'Jogging tracks'),
           ('kids', 'Children\'s play area'), ('park', 'Outdoor playground'), ('banquet', 'Banquet hall'), ('amph', 'Amphitheatre'), ('club', 'Temple'), ('health', 'Hospital'), ('store', 'Bus bay'), ('shield', '3-level basement with visitor parking')]
ic_photos = [('iconia-cricket', 'Cricket ground'), ('iconia-temple', 'Temple'), ('iconia-pool', 'Swimming pool'), ('iconia-badminton', 'Indoor badminton'), ('iconia-hall', 'Banquet hall'), ('iconia-tennis', 'Tennis court'), ('iconia-play', 'Outdoor gym and play'), ('iconia-snooker', 'Snooker')]


def trail(items):
    return '<div class="trail" data-gallery tabindex="0" role="region" aria-label="Photo gallery">%s</div>' % ''.join('<a href="%s" data-lb data-cap="%s">%s<span>%s</span></a>' % (big(n), c, img(n, c, '640px'), c) for n, c in items)


iconia_ld = {'@type': 'ApartmentComplex', '@id': SITE + '/smr-vinay-iconia.html#project', 'name': 'SMR Vinay Iconia',
             'description': '2, 3 and 4 BHK high-rise apartments across 11 towers on 22 acres in Kondapur, near Gachibowli, Hyderabad, by SMR Holdings.',
             'url': SITE + '/smr-vinay-iconia.html', 'image': [SITE + '/assets/og/og-iconia.jpg', SITE + '/' + big('iconia-night'), SITE + '/' + big('iconia-day')],
             'address': {'@type': 'PostalAddress', 'streetAddress': '146, Masjid Banda Main Road', 'addressLocality': 'Kondapur, Hyderabad', 'postalCode': '500084', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
             'geo': {'@type': 'GeoCoordinates', 'latitude': 17.46845, 'longitude': 78.33469},
             'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n.replace('&amp;', '&'), 'value': True} for _, n in ic_amen]}
page('smr-vinay-iconia.html', head('SMR Vinay Iconia, Kondapur: Price, Floor Plans & Towers',
                                   '2, 3 and 4 BHK flats in Kondapur, 1,360 to 3,550 sq.ft. See 51 floor plans, which towers are ready, starting price, TG RERA numbers and distances.',
                                   'smr-vinay-iconia.html', 'og-iconia.jpg', seo.project_ld('iconia', iconia_ld, [('Tower ' + t[0], t[4]) for t in TOWERS], [('iconia-night', 'The towers at night'), ('iconia-aerial', 'The towers by day')] + ic_photos) + [breadcrumb_ld([('projects.html', 'Projects'), ('smr-vinay-iconia.html', 'SMR Vinay Iconia')])], hero_preload('iconia-night', 'iconia-night-m'), 'The towers of SMR Vinay Iconia at night',
                                  kind='RealEstateListing', extra={'mainEntity': {'@id': SITE + '/smr-vinay-iconia.html#project'}})
     + header('projects.html', project='SMR Vinay Iconia') + '''<main id="main">
<section class="hero sub">
  <div class="bg">%(hero)s</div>
  <div class="wrap">
    %(crumbs)s
    <h1 class="h1 lines"><span class="h1n fade-up">SMR Vinay Iconia, Kondapur</span> <span class="ln"><span>Rise into</span></span><span class="ln"><span class="gold it">the skyline.</span></span></h1>
    <p class="lead fade-up d2">Premium 2, 3 and 4 BHK homes in eleven towers, beside Hyderabad's IT and business hub.</p>
    <div class="btns fade-up d3"><a class="btn" href="#plans">Explore 51 floor plans <span class="arr">→</span></a><a class="btn ghost" href="#enquire">Book a private visit</a></div>
  </div>
</section>
%(chap)s

<section class="sec tight dark2"><div class="wrap"><div class="stats s6">
  <div class="s"><b data-count="22">22</b><small>Acres</small></div>
  <div class="s"><b data-count="11">11</b><small>Towers</small></div>
  <div class="s"><b data-count="35">35</b><small>Storeys at the tallest</small></div>
  <div class="s"><b>2,500+</b><small>Homes</small></div>
  <div class="s"><b data-count="2">2</b><small>Clubhouses</small></div>
  <div class="s"><b>₹1.23<span style="font-size:.5em"> Cr*</span></b><small>Starting price</small></div>
</div></div></section>

<section class="sec" id="overview">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>The address</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">A city of its own, <span class="gold it">inside the city.</span></h2>
      <p class="lead" data-r data-d="2">Iconia is a 22-acre gated community on Masjid Banda Main Road, close to the Botanical Garden and AMB Cinemas. Its eleven towers range from about 20 to 35 storeys, so the skyline steps up and down instead of forming a wall.</p>
      <p class="lead" data-r data-d="3">Between the towers you get what most apartments give up: a real cricket ground, an amphitheatre, a temple, a tennis court and long green walks, with the cars kept in a three-level basement.</p>
      <dl class="facts" style="margin-top:34px" data-r data-d="4">
        <div><dt>Developer</dt><dd>SMR Holdings</dd></div><div><dt>Homes</dt><dd>2, 3 &amp; 4 BHK</dd></div>
        <div><dt>Sizes</dt><dd>1,360 to 3,550 sq.ft.</dd></div><div><dt>Planning</dt><dd>100%% Vastu</dd></div>
        <div><dt>Approval</dt><dd>GHMC approved</dd></div><div><dt>TG RERA</dt><dd><a href="#towers" style="border-bottom:1px solid var(--gold)">By tower</a></dd></div>
      </dl>
    </div>
    <div class="frame r45 reveal-img px outline">%(aerial)s</div>
  </div>
</section>

<section id="light" aria-label="Iconia from morning to evening">%(dd)s
  <div class="wrap" style="padding-top:34px"><p class="lead" style="margin:0 auto;text-align:center">Drag the star. Same corner of Iconia, morning coffee to evening walk. <span class="muted">Developer's impression.</span></p></div></section>

<section class="sec" id="towers">
  <div class="wrap">
    <div class="head split" style="align-items:end;margin-bottom:46px"><h2 class="h2" data-r>Five towers. <span class="gold it">Move in now or wait for the view.</span></h2>
    <p class="lead" data-r data-d="1">Move in now, or take the newest floor plans and wait. These are the towers SMR Holdings is currently offering, with the status it publishes for each.</p></div>
    <div class="towers" data-r data-d="2">%(towers)s</div>
    <p class="note" style="margin-top:18px;color:#8d8574">Everest is planned with a sky pool, a sky lounge and a helipad, as advertised by the developer. Status changes as work progresses, so we confirm it before every visit.</p>
  </div>
</section>

<section class="sec light" id="plans">
  <div class="wrap">
    <div class="head"><h2 class="h2" data-r>Find the plan <span class="it" style="color:var(--gold-d)">that fits your life.</span></h2><p class="lead" data-r data-d="1">All 51 published SMR Vinay Iconia floor plans, sorted by size. Pick a home, open the plan, and ask us if it is available.</p></div>
    %(xp)s
    %(list)s
  </div>
</section>

<section class="sec" id="amenities" style="padding-bottom:calc(var(--sec)*.5)">
  <div class="wrap">
    <div class="head split" style="align-items:end;margin-bottom:46px"><h2 class="h2" data-r>Your evenings, <span class="gold it">already planned.</span></h2>
    <p class="lead" data-r data-d="1">Two clubhouses and acres of open ground, for every age in the family.</p></div>
  </div>
  %(trail)s
  <div class="wrap" style="margin-top:40px"><div class="amen dark-amen" data-r>%(amen)s</div>
  <p class="note" style="margin-top:18px;color:#8d8574">Images from SMR Holdings. They are representative and may include styled photography.</p></div>
</section>

<section class="sec light ivory" id="location">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2 class="h2" style="margin:0 0 22px" data-r>Leave later. <span class="it" style="color:var(--gold-d)">Arrive earlier.</span></h2>
      <p class="lead" data-r data-d="1">Kondapur sits between HITEC City and the Financial District, so most of the city's big campuses are under 10 km away.</p>
      <div class="lines3" style="grid-template-columns:1fr;gap:22px;margin-top:34px" data-r data-d="2">
        <div><h3>Schools nearby</h3><p>Meridian, Delhi Public School, Oakridge International, Phoenix Greens and ISB.</p></div>
        <div><h3>Dinner and weekends</h3><p>AMB Cinemas, Inorbit Mall, The Westin, Novotel, Trident and Avasa.</p></div>
        <div><h3>Healthcare</h3><p>AIG Hospitals, Continental, KIMS and Apollo are all in this part of the city.</p></div>
      </div>
      <p style="margin-top:30px"><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query=SMR+Vinay+Iconia+Kondapur+Hyderabad" target="_blank" rel="noopener">Open in Google Maps <span>→</span></a></p>
    </div>
    <div data-r data-d="2">%(dist)s<p class="note" style="margin-top:14px">Approximate road distance. Routes © OpenStreetMap contributors.</p></div>
  </div>
</section>

<section class="sec light" id="specs">
  <div class="wrap split" style="align-items:start">
    <div><h2 class="h2" style="margin:0 0 22px" data-r>What it is <span class="it" style="color:var(--gold-d)">made of.</span></h2>
      <p class="lead" data-r data-d="1">Specifications as published for the project. Details can differ between towers, and we will share the sheet for the one you choose.</p>
      <div class="price" style="margin-top:34px;border-color:var(--line-d);background:linear-gradient(145deg,rgba(201,164,92,.14),rgba(201,164,92,0) 60%%)" data-r data-d="2">
        <small style="color:var(--gold-d)">Starting from</small><b style="color:var(--dark-text)">₹1.23 Cr<span style="font-size:.4em">*</span></b>
        <p style="color:#5d5646">*Subject to availability. Price depends on tower, floor, facing and size. GST, registration, corpus and maintenance are extra.</p>
      </div>
    </div>
    <div class="acc" data-r data-d="2">%(specs)s</div>
  </div>
</section>

%(faq)s
%(recap)s
%(enq)s
%(next)s
</main>
%(abar)s
''' % dict(hero=hero_pic('iconia-night', 'iconia-night-m', 'Aerial view of the eleven Iconia towers lit up at night'), crumbs=crumbs([('projects.html', 'Projects'), (None, 'SMR Vinay Iconia')]),
           chap=chapters('The Skyline', [('overview', 'Overview'), ('towers', 'Towers'), ('plans', 'Floor plans'), ('amenities', 'Amenities'), ('location', 'Location'), ('specs', 'Specifications'), ('questions', 'Questions')], 'SMR Vinay Iconia'),
           aerial=img('iconia-aerial', 'Aerial view of the Iconia towers in Kondapur by day', '(max-width:960px) 100vw, 45vw', attrs='style="object-position:44% 50%"'),
           dd=daydusk('iconia-day', 'iconia-dusk', 'Iconia towers, clubhouse and basketball court'), towers=''.join(tower_card(t) for t in TOWERS),
           xp=explorer('ic', iconia_groups(), 'SMR Vinay Iconia', 'Bedrooms', 'Size in square feet'), list=seo.plan_list('iconia'), faq=seo.faq_section('iconia'), trail=trail(ic_photos),
           amen=''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in ic_amen),
           dist=dist_table([('Work', [('Gachibowli', 5), ('HITEC City, Cyber Towers', 7), ('Microsoft campus', 7), ('Financial District', 9)]),
                            ('Life', [('Botanical Garden', 4), ('AMB Cinemas', 4), ('ISB', 6), ('HITEX', 8), ('Inorbit Mall', 8)]),
                            ('Getting around', [('Raidurg Metro', 6), ('Miyapur Metro', 9), ('RGI Airport', 36)])]),
           specs=spec_acc(iconia_specs),
           recap=recap('Iconia in <span class="gold it">one breath.</span>', [('22', 'acres, with a cricket ground in the middle of the city'), ('5 km', 'to Gachibowli by road'), ('₹1.23<small> Cr*</small>', 'is where prices start')]),
           enq=enquiry('See the city <span class="gold it">from your floor.</span>', None, 'SMR Vinay Iconia', 'iconia-dusk'), next=next_up('vessella'), abar=abar('SMR Vinay Iconia'))
     + footer())

# =====================================================================
# Vessella Woods
# =====================================================================


def woods_groups():
    f = lambda n: '{:,} sq.ft.'.format(n)
    out = []
    for face in ('East', 'West'):
        items = [dict(label='%d' % p['plot'], sub='sq.yd. plot, ' + '{:,} sq.ft.'.format(p['total']), title='%s-facing, %d sq.yd.' % (face, p['plot']), eb='Ground + 2 floors',
                      rows=[['Ground floor', f(p['ground'])], ['First floor', f(p['first'])], ['Second floor', f(p['second'])], ['Total built-up', f(p['total'])]], views=p['views'])
                 for p in load('woods_plans.json') if p['facing'] == face]
        out.append(dict(label=face + '-facing', items=items))
    return out


ves_in = [('banquet', 'Banquet hall'), ('gym', 'Gym'), ('court', 'Squash court'), ('games', 'Table tennis &amp; indoor games'), ('yoga', 'Aerobics &amp; yoga studio'), ('spa', 'Spa &amp; salon'), ('key', 'Guest bedrooms'), ('park', 'Terrace garden'), ('work', '24-hour reception')]
ves_out = [('pool', 'Swimming pool'), ('park', 'Central park'), ('court', 'Tennis court'), ('court', 'Basketball court'), ('run', 'Jogging track'), ('kids', 'Children\'s play area'), ('club', 'Outdoor party area')]
ves_photos = [('vessella-clubhouse', 'The clubhouse'), ('vessella-reception', 'Reception'), ('vessella-gym', 'Gym'), ('vessella-squash', 'Squash court'), ('vessella-games', 'Games room'), ('vessella-spa', 'Spa'), ('vessella-banquet', 'Banquet hall'), ('vessella-rooftop', 'Rooftop garden'), ('vessella-tennis', 'Tennis at night')]
ves_grid = [('vessella-street', 'The street, developer\'s render'), ('vessella-villa-dusk', 'A villa at dusk'), ('vessella-lawn', 'Central lawn'), ('vessella-pergola', 'Pergola walk'), ('vessella-play', 'Children\'s play area'), ('vessella-dining', 'Dining, styled villa'), ('vessella-theatre', 'Home theatre, styled villa'), ('vessella-bedroom', 'Bedroom, styled villa')]
ves_specs = [
    ('Structure', ['RCC framed structure', 'Red brick, aerocon, fly-ash or solid block masonry', 'Internal: sand-faced cement plaster. External: double-coat cement plaster']),
    ('Flooring', ['Vitrified tiles in foyer, living, family and dining', 'Laminated wooden flooring in bedrooms and home theatre', 'Vitrified or ceramic tiles for toilet floors and walls up to lintel height', 'Anti-skid flooring on balconies', 'Ceramic tiles in the staff room']),
    ('Doors &amp; windows', ['Main door: teak wood frame and shutter with polyurethane finish', 'Internal doors: hardwood frame and flush shutter with polyurethane finish', 'Hafele, Yale, Dorma or equivalent hardware', 'uPVC windows and French doors with toughened glass']),
    ('Bathrooms &amp; plumbing', ['Water-efficient fittings from Kohler, Duravit, Vitra or equivalent', 'Granite counters in every bathroom', 'Pressure-tested CPVC water lines', 'Hydro-pneumatic supply for steady pressure', 'Separate RO water provision for each villa']),
    ('Electrical &amp; data', ['100% DG power backup', 'Fire-retardant, low-smoke wiring', 'Legrand, Schneider, Panasonic or equivalent switches', 'Broadband, telephone and TV points in the living room and all bedrooms', 'Intercom throughout, Wi-Fi in the clubhouse']),
    ('Lift, water &amp; security', ['Provision for a hydraulic lift in every villa', 'Water treatment plant and rainwater recharge', 'Solar-powered security fence on the compound wall', 'Boom barriers with long-range readers', 'Monitored CCTV in common areas and clubhouse']),
]
ves_ld = {'@type': 'GatedResidenceCommunity', '@id': SITE + '/vessella-woods.html#project', 'name': 'Vessella Woods',
          'description': '82 ready-to-move luxury villas on 9.1 acres by Vessella Group in Kondapur, Hyderabad, with a clubhouse, swimming pool and sports courts. TG RERA P02400000018.',
          'url': SITE + '/vessella-woods.html', 'image': [SITE + '/assets/og/og-vessella.jpg', SITE + '/' + big('vessella-sunset'), SITE + '/' + big('vessella-gate')],
          'address': {'@type': 'PostalAddress', 'addressLocality': 'Kondapur, Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
          'geo': {'@type': 'GeoCoordinates', 'latitude': 17.48515, 'longitude': 78.33912}, 
          'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n.replace('&amp;', '&'), 'value': True} for _, n in ves_in + ves_out]}
page('vessella-woods.html', head('Vessella Woods, Kondapur: 4 BHK Villas & Floor Plans',
                                 'Ready-to-move 4 BHK villas in Kondapur, Hyderabad. See 19 layouts from 3,243 to 4,467 sq.ft., photos, master plan, distances and TG RERA P02400000018.',
                                 'vessella-woods.html', 'og-vessella.jpg', seo.project_ld('vessella', ves_ld, [('Vessella Woods', 'P02400000018')], [('vessella-sunset', 'East-facing villa at sunset'), ('vessella-gate', 'The entrance')] + ves_photos + ves_grid) + [breadcrumb_ld([('projects.html', 'Projects'), ('vessella-woods.html', 'Vessella Woods')])], hero_preload('vessella-sunset', 'vessella-sunset-m'), 'A Vessella Woods villa at sunset',
                                  kind='RealEstateListing', extra={'mainEntity': {'@id': SITE + '/vessella-woods.html#project'}})
     + header('projects.html', project='Vessella Woods') + '''<main id="main">
<section class="hero sub">
  <div class="bg">%(hero)s</div>
  <div class="wrap">
    %(crumbs)s
    <h1 class="h1 lines"><span class="h1n fade-up">Vessella Woods, Kondapur</span> <span class="ln"><span>Come home to</span></span><span class="ln"><span class="gold it">the woods.</span></span></h1>
    <p class="lead fade-up d2">Eighty-two finished 4 BHK villas in a gated community, minutes from Gachibowli and HITEC City.</p>
    <div class="btns fade-up d3"><a class="btn" href="#plans">Pick your villa <span class="arr">→</span></a><a class="btn ghost" href="#enquire">Book a private visit</a></div>
  </div>
</section>
%(chap)s

<section class="sec tight dark2"><div class="wrap"><div class="stats s6">
  <div class="s"><b data-count="82">82</b><small>Villas in all</small></div>
  <div class="s"><b data-count="9.1">9.1</b><small>Acres</small></div>
  <div class="s"><b>4 BHK</b><small>Ground + 2 floors</small></div>
  <div class="s"><b data-count="340">340</b><small>Sq.yd. largest plot</small></div>
  <div class="s"><b data-count="4467">4,467</b><small>Sq.ft. largest villa</small></div>
  <div class="s"><b>Ready</b><small>To move in</small></div>
</div></div></section>

<section class="sec" id="overview">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>The address</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">The trees have <span class="gold it">already grown.</span></h2>
      <p class="lead" data-r data-d="2">Most villas are sold as a promise. This one you can walk through. Vessella Woods is complete and lived in, so the gardens are mature, the clubhouse is running and the neighbours are home.</p>
      <p class="lead" data-r data-d="3">Each villa rises three floors, with a tall glass stairwell in the middle, a family lounge upstairs, a multipurpose hall and open terrace on top, and a shaft ready for your own lift.</p>
      <dl class="facts" style="margin-top:34px" data-r data-d="4">
        <div><dt>Developer</dt><dd>Vessella Group</dd></div><div><dt>Homes</dt><dd>4 BHK villas</dd></div>
        <div><dt>Built-up</dt><dd>3,243 to 4,467 sq.ft.</dd></div><div><dt>Plots</dt><dd>228 to 340 sq.yd.</dd></div>
        <div><dt>Status</dt><dd>Ready to move</dd></div><div><dt>TG RERA</dt><dd>P02400000018</dd></div>
      </dl>
    </div>
    <div class="frame r45 reveal-img outline">%(villa)s<div class="cap" style="text-transform:none;letter-spacing:0;font-size:13.5px">The avenue at dusk, photographed on site</div></div>
  </div>
</section>

<section style="padding:0"><div class="frame px" style="height:clamp(380px,78vh,820px)">%(gate)s<div class="cap" style="text-transform:none;letter-spacing:0;font-size:14px">The entrance, photographed on site</div></div></section>

<section class="sec light ivory" id="masterplan">
  <div class="wrap">
    <div class="head split" style="align-items:end;margin-bottom:46px"><h2 class="h2" data-r>One park. <span class="it" style="color:var(--gold-d)">Every villa within a stroll.</span></h2>
    <p class="lead" data-r data-d="1">Four streets of villas wrap around a central park. Clubhouse and gate sit at one end, and the pool at the other.</p></div>
    <div data-gallery data-r="zoom"><a href="%(mp_big)s" data-lb data-cap="Vessella Woods master plan" class="frame" style="display:block;background:#fff;cursor:zoom-in">%(mp)s</a></div>
    <p class="note" style="margin-top:12px">Tap to enlarge. Master plan from Vessella Group.</p>
  </div>
</section>

<section class="sec light" id="plans">
  <div class="wrap">
    <div class="head"><h2 class="h2" data-r>Nineteen layouts. <span class="it" style="color:var(--gold-d)">Which is yours?</span></h2><p class="lead" data-r data-d="1">Every Vessella Woods floor plan, from 3,243 to 4,467 sq.ft. Start with the direction you want to face, then the plot. The plans and areas are the developer's own.</p></div>
    %(xp)s
    %(list)s
    <p class="note" style="margin-top:16px">Not every layout is available at any one time. Ask us which plots are on offer today.</p>
  </div>
</section>

<section class="sec" id="clubhouse" style="padding-bottom:calc(var(--sec)*.5)">
  <div class="wrap"><div class="head split" style="align-items:end;margin-bottom:46px"><h2 class="h2" data-r>A clubhouse you can <span class="gold it">use tonight.</span></h2>
    <p class="lead" data-r data-d="1">These are photographs, not renders. Warm wood, stone and glass, a full gym, a squash court and a roof garden for the evening.</p></div></div>
  %(trail)s
  <div class="wrap" style="margin-top:40px"><div class="amen dark-amen" data-r>%(amen)s</div></div>
</section>

<section class="sec dark2" id="gallery">
  <div class="wrap">
    <div class="head center"><h2 class="h2" data-r>Life in <span class="gold it">the Woods</span></h2></div>
    <div class="mosaic" data-gallery>%(mosaic)s</div>
    <p class="note center" style="margin-top:18px;color:#8d8574">Images from Vessella Group. Interiors show furnished villas. Furnishings are not included.</p>
  </div>
</section>

<section class="sec light ivory" id="location">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2 class="h2" style="margin:0 0 22px" data-r>Quiet street. <span class="it" style="color:var(--gold-d)">Connected city.</span></h2>
      <p class="lead" data-r data-d="1">Set in Narne Estates at the northern edge of Kondapur, the Woods is away from the main-road traffic and still under 10 km from HITEC City.</p>
      <div data-gallery data-r data-d="2" style="margin-top:30px"><a href="%(map_big)s" data-lb data-cap="Vessella Woods location map (not to scale)" class="frame r32" style="display:block;cursor:zoom-in;background:#fff">%(map)s</a></div>
      <p class="note" style="margin-top:12px">Location map from Vessella Group, not to scale.</p>
      <p style="margin-top:20px"><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query=Vessella+Woods+Kondapur+Hyderabad" target="_blank" rel="noopener">Open in Google Maps <span>→</span></a></p>
    </div>
    <div data-r data-d="2">%(dist)s<p class="note" style="margin-top:14px">Approximate road distance. Routes © OpenStreetMap contributors.</p></div>
  </div>
</section>

<section class="sec light" id="specs">
  <div class="wrap split" style="align-items:start">
    <div><h2 class="h2" style="margin:0 0 22px" data-r>Teak at the door. <span class="it" style="color:var(--gold-d)">Quiet inside.</span></h2>
      <p class="lead" data-r data-d="1">The developer's original specification. Since these villas are finished, many owners have gone further, so ask us what comes with each one.</p></div>
    <div class="acc" data-r data-d="2">%(specs)s</div>
  </div>
</section>

%(faq)s
%(recap)s
%(enq)s
%(next)s
</main>
%(abar)s
''' % dict(hero=hero_pic('vessella-sunset', 'vessella-sunset-m', 'An east-facing Vessella Woods villa at sunset, developer\'s render'), crumbs=crumbs([('projects.html', 'Projects'), (None, 'Vessella Woods')]),
           chap=chapters('The Woods', [('overview', 'Overview'), ('masterplan', 'Master plan'), ('plans', 'Floor plans'), ('clubhouse', 'Clubhouse'), ('gallery', 'Gallery'), ('location', 'Location'), ('specs', 'Specifications'), ('questions', 'Questions')], 'Vessella Woods'),
           villa=img('vessella-avenue', 'Tree-lined avenue of villas at Vessella Woods at dusk', '(max-width:960px) 100vw, 45vw', attrs='style="object-position:50% 100%"'), gate=img('vessella-gate', 'The entrance gateway of Vessella Woods', '100vw'),
           mp=img('vessella-masterplan', 'Vessella Woods master plan', '(max-width:1240px) 100vw, 1240px'), mp_big=big('vessella-masterplan'),
           xp=explorer('vw', woods_groups(), 'Vessella Woods', 'Facing', 'Plot size in square yards'), list=seo.plan_list('vessella'), faq=seo.faq_section('vessella'), trail=trail(ves_photos),
           amen=''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in ves_in + ves_out),
           mosaic=''.join('<a href="%s" data-lb data-cap="%s" class="%s">%s</a>' % (big(n), c, cls, img(n, c, '(max-width:760px) 50vw, 50vw')) for (n, c), cls in zip(ves_grid, ['m-a wide', 'm-b', 'm-c', 'm-d', 'm-e', 'm-c', 'm-d', 'm-e'])),
           map=img('vessella-map', 'Location map of Vessella Woods', '(max-width:960px) 100vw, 45vw'), map_big=big('vessella-map'),
           dist=dist_table([('Work', [('Gachibowli', 7), ('HITEC City, Cyber Towers', 9), ('Microsoft campus', 9), ('Financial District', 11)]),
                            ('Life', [('Botanical Garden', 5), ('AMB Cinemas', 6), ('HITEX', 7), ('ISB', 8), ('Inorbit Mall', 10)]),
                            ('Getting around', [('Miyapur Metro', 7), ('Raidurg Metro', 8), ('RGI Airport', 37)])]),
           specs=spec_acc(ves_specs),
           recap=recap('The Woods in <span class="gold it">one breath.</span>', [('82', 'villas, and not one more'), ('Ready', 'to walk through, and to move into'), ('19', 'layouts, facing east or west')]),
           enq=enquiry('Walk under <span class="gold it">the trees.</span>', None, 'Vessella Woods', 'vessella-avenue'), next=next_up('ameya'), abar=abar('Vessella Woods'))
     + footer())

# =====================================================================
# Orange County (sold out)
# =====================================================================
page('orange-county-miyapur.html', head('Orange County, Miyapur: Flat Sizes, Resale & Area Guide',
                                        'Orange County, Miyapur is sold out. See the 2 and 3 BHK home sizes, what is nearby, how to sell or find a resale here, and the closest homes available now.',
                                        'orange-county-miyapur.html', 'og-home.jpg', [breadcrumb_ld([('projects.html', 'Projects'), ('orange-county-miyapur.html', 'Orange County')])])
     + header('projects.html') + '''<main id="main">
<section class="hero sub">
  <div class="bg art in" style="position:absolute;opacity:.7">%(art)s</div>
  <div class="wrap">
    %(crumbs)s
    <span class="badge" style="position:static;display:inline-block">Sold out</span>
    <h1 class="h1 lines"><span class="h1n fade-up">Orange County, Miyapur</span> <span class="ln"><span>Every door</span></span><span class="ln"><span class="gold it">has a family.</span></span></h1>
    <p class="lead fade-up d2">All of its 2 and 3 BHK homes have found their owners. Thank you to the families who trusted us.</p>
    <div class="btns fade-up d3"><a class="btn" href="#now">See what is available now <span class="arr">→</span></a><a class="btn ghost" href="%(wa_re)s" target="_blank" rel="noopener">Ask about a resale</a></div>
  </div>
</section>

<section class="sec tight dark2"><div class="wrap"><div class="stats">
  <div class="s"><b>2 &amp; 3</b><small>BHK apartments</small></div>
  <div class="s"><b data-count="1210">1,210</b><small>Sq.ft. 2 BHK</small></div>
  <div class="s"><b data-count="1470">1,470</b><small>Sq.ft. largest 3 BHK</small></div>
  <div class="s"><b data-count="0">0</b><small>Homes left</small></div>
</div></div></section>

<section class="sec light">
  <div class="wrap split" style="align-items:start">
    <div>
      <h2 class="h2" style="margin:0 0 22px" data-r>The homes <span class="it" style="color:var(--gold-d)">inside.</span></h2>
      <p class="lead" data-r data-d="1">A single mid-rise building of family apartments, lived in and settled. Shared services include power backup, security with CCTV, fire safety and rainwater harvesting.</p>
      <table class="times" data-r data-d="2" style="margin-top:12px"><tr><th>Home</th><th style="text-align:right">Built-up area</th></tr>
        <tr><td>2 BHK</td><td>1,210 sq.ft.</td></tr><tr><td>3 BHK</td><td>1,350 sq.ft.</td></tr><tr><td>3 BHK</td><td>1,370 sq.ft.</td></tr><tr><td>3 BHK</td><td>1,470 sq.ft.</td></tr></table>
      <p class="note" style="margin-top:14px">Sizes and services as shown in public listings.</p>
    </div>
    <div>
      <h2 class="h2" style="margin:0 0 22px" data-r>Why people <span class="it" style="color:var(--gold-d)">choose Miyapur.</span></h2>
      <div class="lines3" style="grid-template-columns:1fr;gap:26px" data-r data-d="1">
        <div><h3>The first seat on the metro</h3><p>Miyapur is where the Red Line begins, with direct trains through Ameerpet to LB Nagar.</p></div>
        <div><h3>The highway at hand</h3><p>National Highway 65 links the area to Kukatpally on one side and Patancheru and the Outer Ring Road on the other.</p></div>
        <div><h3>Everything a week needs</h3><p>Schools such as Vikas The Concept School and Sentia The Global School, Srikara and Mirra hospitals, and GSM Mall for the weekend.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <h2 class="h2" data-r>Own a home here? <span class="gold it">We can sell it for you.</span></h2>
    <div data-r data-d="1"><p class="lead">If you are thinking of selling, tell us the size and floor, and we will tell you honestly what it could fetch.</p>
      <div class="btns"><a class="btn" href="%(wa_sell)s" target="_blank" rel="noopener">Sell my home <span class="arr">→</span></a></div></div>
  </div>
</section>

<section class="sec dark2" id="now"><div class="wrap">
  <div class="head"><h2 class="h2" data-r>Loved Miyapur? <span class="gold it">Look here next.</span></h2><p class="lead" data-r data-d="1">Both are in Kondapur, about 7 to 9 km from Miyapur Metro by road.</p></div>
  %(rows)s
</div></section>
%(enq)s
</main>
''' % dict(art=tower_svg(), crumbs=crumbs([('projects.html', 'Projects'), (None, 'Orange County')]),
           wa_re=wa('Hello Sithara Properties, please tell me if a resale comes up at Orange County, Miyapur.'),
           wa_sell=wa('Hello Sithara Properties, I own a home at Orange County, Miyapur and would like to discuss selling it.'),
           rows=proj_row('iconia', '01', photo('iconia-day', 'Iconia towers and clubhouse by day'), badge='Now selling') + proj_row('vessella', '02', photo('vessella-street', 'A street of villas at Vessella Woods'), rev=True, badge='Ready to move'),
           enq=enquiry('Find your next home', 'Tell us what you loved about Miyapur and we will suggest the closest match from the projects we are selling now.', None, 'iconia-dusk'))
     + footer())

# =====================================================================
# About
# =====================================================================
razak_ld = {'@type': 'Person', '@id': SITE + '/about.html#razak', 'name': 'Razak Shaik', 'jobTitle': 'Founder & Principal Advisor',
            'worksFor': {'@id': SITE + '/#org'}, 'description': 'Founder of Sithara Properties, Hyderabad. Master\'s degree in Dallas, Texas; former Salesforce professional; years of experience in marketing and Indian real estate.',
            'knowsAbout': ['Hyderabad real estate', 'Luxury villas', 'Residential property investment', 'Marketing'], 'knowsLanguage': ['en', 'hi', 'te'],
            'homeLocation': {'@type': 'City', 'name': 'Hyderabad'}}
page('about.html', head('Razak Shaik, Real Estate Advisor in Hyderabad | Sithara',
                        'Meet Razak Shaik, founder of Sithara Properties. US-educated, formerly with Salesforce, and your one advisor for buying a premium home in Hyderabad.',
                        'about.html', 'og-about.jpg', [razak_ld, breadcrumb_ld([('about.html', 'About')])], None, 'Razak Shaik, founder of Sithara Properties', kind=['AboutPage', 'ProfilePage'], extra={'mainEntity': {'@id': SITE + '/about.html#razak'}})
     + header('about.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %(crumbs)s
    <span class="eyebrow fade-up">About Sithara Properties</span>
    <h1 class="h1 lines" style="margin-top:22px;max-width:15ch"><span class="ln"><span>A trusted name</span></span><span class="ln"><span>in Hyderabad</span></span><span class="ln"><span class="gold it">real estate.</span></span></h1>
  </div>
</section>

<section class="sec" style="padding-top:20px">
  <div class="wrap founder">
    <div class="portrait" data-r="zoom">
      <span class="mono gold">RS</span>
      <div class="plate"><b>Razak Shaik</b><small>Founder &amp; Principal Advisor</small></div>
    </div>
    <div>
      <span class="eyebrow" data-r>Meet the founder</span>
      <h2 class="h2" style="margin:22px 0 10px" data-r data-d="1">Razak <span class="gold it">Shaik</span></h2>
      <p class="quote" data-r data-d="2">Honest advice first. The right home follows.</p>
      <p class="lead" data-r data-d="3">Razak founded Sithara Properties to bring a different standard to buying a home in Hyderabad: fewer, better projects, explained honestly and managed professionally from the first conversation to handover.</p>
      <p class="lead" data-r data-d="3">He earned his Master's degree in Dallas, Texas and went on to work with Salesforce, the global leader in customer relationship software. There he learned how the world's best companies listen to clients, keep promises and measure what matters. He has since built years of experience in marketing and in Indian real estate, and today advises families and professionals on some of the most sought-after addresses in west Hyderabad.</p>
      <p class="lead" data-r data-d="4">Sithara holds the mandate to sell every project it lists, so clients deal directly with an authorised partner of the developer, never a chain of middlemen.</p>
      <ul class="creds" data-r data-d="4">
        <li>%(ic_edu)s<div><b>Master's, Dallas, Texas</b><span>International business education</span></div></li>
        <li>%(ic_cloud)s<div><b>Salesforce alumnus</b><span>Global standard of client care</span></div></li>
        <li>%(ic_globe)s<div><b>Global perspective</b><span>Experience across the US and India</span></div></li>
        <li>%(ic_chat)s<div><b>Multilingual</b><span>English, Hindi and Telugu</span></div></li>
      </ul>
      <div class="btns"><a class="btn" href="%(wa_r)s" target="_blank" rel="noopener">Talk to Razak <span class="arr">→</span></a><a class="btn ghost" href="tel:+%(p)s">Call %(pd)s</a></div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">%(mq)s%(mq)s</div></div>

<section class="sec dark2">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>What we stand for</span><h2 class="h2" data-r data-d="1">Our <span class="gold it">principles</span></h2></div>
    <div class="pillars">
      <div class="pillar" data-r><span class="n">i.</span><h3>Integrity</h3><p>Honest advice, even when it means recommending a different project, or waiting.</p>%(ic_shield)s</div>
      <div class="pillar" data-r data-d="1"><span class="n">ii.</span><h3>Transparency</h3><p>Every charge, approval and timeline in writing before you commit.</p>%(ic_doc)s</div>
      <div class="pillar" data-r data-d="2"><span class="n">iii.</span><h3>Expertise</h3><p>Deep knowledge of each project's plans, facings and neighbourhood.</p>%(ic_compass)s</div>
      <div class="pillar" data-r data-d="3"><span class="n">iv.</span><h3>Partnership</h3><p>One advisor from your first visit to registration and handover.</p>%(ic_key)s</div>
    </div>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>What we help with</span><h2 class="h2" data-r data-d="1">Buying and selling, <span class="it" style="color:var(--gold-d)">done properly.</span></h2></div>
    <div class="amen" data-r>
      <div>%(ic_club)s<span>Luxury villas</span></div><div>%(ic_lift)s<span>Premium apartments</span></div><div>%(ic_key)s<span>Flats &amp; independent houses</span></div><div>%(ic_globe)s<span>Investment advice</span></div>
      <div>%(ic_compass)s<span>Site visits &amp; comparisons</span></div><div>%(ic_doc)s<span>Paperwork &amp; registration</span></div><div>%(ic_hand)s<span>Pricing &amp; payment plans</span></div><div>%(ic_store)s<span>Selling your property</span></div>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="bg">%(ctaimg)s</div>
  <div class="wrap">
    <span class="eyebrow c" data-r>Let's talk</span>
    <h2 class="h2" data-r data-d="1">Start your search with <span class="gold it">someone you can trust.</span></h2>
    <div class="btns" data-r data-d="2"><a class="btn" href="contact.html">Contact us <span class="arr">→</span></a><a class="btn ghost" href="projects.html">View projects</a></div>
  </div>
</section>
</main>
''' % dict(crumbs=crumbs([(None, 'About')]), ic_edu=icon('edu'), ic_cloud=icon('cloud'), ic_globe=icon('globe'), ic_chat=icon('chat'), ic_shield=icon('shield'), ic_doc=icon('doc'),
           ic_compass=icon('compass'), ic_key=icon('key'), ic_club=icon('club'), ic_lift=icon('lift'), ic_hand=icon('hand'), ic_store=icon('store'),
           wa_r=wa('Hello Razak, I would like to talk about buying a home in Hyderabad.'), p=PHONE, pd=PHONE_DISPLAY,
           mq=''.join('<span>%s</span>' % s for s in ['Integrity', 'Transparency', 'Expertise', 'Partnership', 'Discover', 'Invest', 'Own']),
           ctaimg=img('ameya-villa-east', '', '100vw'))
     + footer())

# =====================================================================
# Gallery
# =====================================================================
all_g = gallery_items + [('ameya-masterplan', 'Master plan')]
classes = ['m-a wide', 'm-b', 'm-c', 'm-d', 'm-e', 'm-f wide', 'm-g', 'm-c', 'm-d', 'm-e', 'm-f', 'm-g', 'm-h wide']
page('gallery.html', head('Photos: Ameya, Iconia & Vessella Woods | Sithara Properties',
                          'See Ameya by Tattva, SMR Vinay Iconia and Vessella Woods in pictures: villas, towers, clubhouses, pools, gardens and gateways across west Hyderabad.',
                          'gallery.html', 'og-ameya.jpg', [breadcrumb_ld([('gallery.html', 'Gallery')])], kind='CollectionPage')
     + header('gallery.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Gallery</span>
    <h1 class="h1 lines" style="margin-top:22px"><span class="ln"><span>A closer</span></span><span class="ln"><span class="gold it">look.</span></span></h1>
    <p class="lead fade-up d2" style="margin-top:22px">The Garden, the Skyline and the Woods. Tap any picture to see it full screen.</p>
  </div>
</section>
<section class="sec" id="garden" style="padding-top:10px"><div class="wrap">
  <div class="head"><h2 class="h2" data-r>The Garden</h2><p class="lead" data-r data-d="1">Ameya by Tattva, Patancheru. <a class="link" href="ameya-by-tattva.html" style="margin-left:10px">See the project <span>→</span></a></p></div>
  <div class="mosaic" data-gallery>%s</div>
</div></section>
<section class="sec dark2" id="skyline"><div class="wrap">
  <div class="head"><h2 class="h2" data-r>The Skyline</h2><p class="lead" data-r data-d="1">SMR Vinay Iconia, Kondapur. <a class="link" href="smr-vinay-iconia.html" style="margin-left:10px">See the project <span>→</span></a></p></div>
  <div class="mosaic" data-gallery>%s</div>
</div></section>
<section class="sec" id="woods"><div class="wrap">
  <div class="head"><h2 class="h2" data-r>The Woods</h2><p class="lead" data-r data-d="1">Vessella Woods, Kondapur. <a class="link" href="vessella-woods.html" style="margin-left:10px">See the project <span>→</span></a></p></div>
  <div class="mosaic" data-gallery>%s</div>
  <p class="note center" style="margin-top:18px;color:#8d8574">Images provided by the developers. Renders are artistic impressions.</p>
</div></section>
</main>
''' % (crumbs([(None, 'Gallery')]), mosaic('Ameya by Tattva', all_g, classes),
       mosaic('SMR Vinay Iconia', [('iconia-night', 'The towers at night'), ('iconia-aerial', 'The towers by day'), ('iconia-day', 'Central landscape, morning'), ('iconia-dusk', 'Central landscape, evening'), ('iconia-stanley', 'Tower Stanley')] + ic_photos[:4], ['m-a wide', 'm-b', 'm-f wide', 'm-g', 'm-c', 'm-d', 'm-e', 'm-f', 'm-g']),
       mosaic('Vessella Woods', [('vessella-sunset', 'East-facing villa'), ('vessella-villa-dusk', 'A villa at dusk'), ('vessella-gate', 'The entrance'), ('vessella-west', 'West-facing villa'), ('vessella-rooftop', 'Rooftop garden'), ('vessella-aerial', 'The community from above'), ('vessella-garden', 'Garden'), ('vessella-clubhouse', 'The clubhouse'), ('vessella-lounge', 'Lounge'), ('vessella-gym', 'Gym'), ('vessella-play', 'Children\'s play area')], ['m-a wide', 'm-b', 'm-f wide', 'm-g', 'm-c', 'm-d', 'm-e', 'm-b', 'm-a wide', 'm-f', 'm-g']))
     + footer())

# =====================================================================
# Contact
# =====================================================================
page('contact.html', head('Book a Site Visit in Hyderabad | Sithara Properties',
                          'Call or WhatsApp Sithara Properties on +91 77024 00616 to book a private site visit in Hyderabad. We speak English, Hindi and Telugu.',
                          'contact.html', 'og-home.jpg', [breadcrumb_ld([('contact.html', 'Contact')])], kind='ContactPage', extra={'mainEntity': {'@id': SITE + '/#org'}})
     + header('contact.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Contact</span>
    <h1 class="h1 lines" style="margin-top:22px"><span class="ln"><span>Let's find</span></span><span class="ln"><span class="gold it">your address.</span></span></h1>
  </div>
</section>
<section class="sec" style="padding-top:10px">
  <div class="wrap split" style="align-items:start">
    <div>
      <p class="lead" data-r>The quickest way to reach us is WhatsApp. Send a message any time and Razak or the team will get back to you.</p>
      <ul class="contact-list" style="margin-top:20px" data-r data-d="1">
        <li>%s<div><small>Call</small><a href="tel:+%s">%s</a></div></li>
        <li>%s<div><small>WhatsApp</small><a href="%s" target="_blank" rel="noopener">Chat with us</a></div></li>
        <li>%s<div><small>Email</small><a href="mailto:%s">%s</a></div></li>
        <li>%s<div><small>Based in</small><p>Hyderabad, Telangana</p></div></li>
        <li>%s<div><small>We speak</small><p>English · हिन्दी · తెలుగు</p></div></li>
      </ul>
    </div>
    <div>%s</div>
  </div>
</section>
</main>
''' % (crumbs([(None, 'Contact')]), icon('phone'), PHONE, PHONE_DISPLAY, icon('wa'), wa('Hello Sithara Properties, I have an enquiry.'), icon('mail'), EMAIL, EMAIL, icon('pin'), icon('chat'),
       form_html(None, 'c').replace(' data-r data-d="2"', ''))
     + footer())

# =====================================================================
# Privacy, 404, redirects
# =====================================================================
page('privacy-terms.html', head('Privacy & Terms | Sithara Properties', 'Privacy policy and website terms for Sithara Properties, Hyderabad.', 'privacy-terms.html', 'og-home.jpg')
     + header('', solid=True) + '''<main id="main"><section class="sec light" style="padding-top:calc(var(--hdr) + 80px)"><div class="wrap legal">
<span class="eyebrow">Legal</span><h1 class="h2" style="margin:20px 0 10px;color:var(--dark-text)">Privacy &amp; Terms</h1>
<h2>About this website</h2><p>This website is operated by Sithara Properties, a real estate advisory based in Hyderabad, Telangana. It gives general information about the projects we represent.</p>
<h2>RERA</h2><p>Every project we represent is registered with Telangana RERA. Registration numbers are shown on each project page where available, and we share full approval details on request. You can verify any registration at <a href="https://rera.telangana.gov.in" rel="noopener" target="_blank">rera.telangana.gov.in</a>.</p>
<h2>Information on this site</h2><ul><li>Project details, images, plans, prices and availability are indicative and may change without notice.</li><li>Images are artistic impressions or illustrations and may not show the final product.</li><li>Prices shown exclude extra charges and taxes unless stated. Please confirm current details with our team before making any decision.</li></ul>
<h2>Your enquiries and privacy</h2><ul><li>The enquiry form does not store your details on this website. It opens WhatsApp with a pre-filled message, which you choose to send.</li><li>Your browser remembers the last project you viewed, so we can offer to take you back to it. This stays on your device and is never sent to us.</li><li>We use the name, phone number and message you share only to reply to your enquiry and arrange site visits.</li><li>We do not sell your personal information.</li><li>To ask us to delete the details you shared, email <a href="mailto:%s">%s</a>.</li></ul>
<h2>Contact</h2><p>Sithara Properties, Hyderabad, Telangana<br>Phone: %s<br>Email: <a href="mailto:%s">%s</a></p>
</div></section></main>
''' % (EMAIL, EMAIL, PHONE_DISPLAY, EMAIL, EMAIL) + footer())

page('404.html', head('Page not found | Sithara Properties', 'The page you were looking for could not be found.', '404.html').replace('index, follow', 'noindex')
     + header('') + '''<main id="main"><section class="hero short" style="min-height:80vh"><div class="wrap">
<span class="eyebrow">Error 404</span><h1 class="h1" style="margin:22px 0">This address is <span class="gold it">not on our map.</span></h1>
<p class="lead">The page may have moved. Try one of these instead.</p>
<div class="btns" style="margin-top:30px"><a class="btn" href="index.html">Home <span class="arr">→</span></a><a class="btn ghost" href="projects.html">Projects</a><a class="btn ghost" href="contact.html">Contact</a></div>
</div></section></main>
''' + footer())


def redirect(path, to, title):
    return '''<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><title>%s | Sithara Properties</title>
<link rel="canonical" href="%s/"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url=%s">
<script>location.replace('%s'+location.hash)</script></head><body style="background:#0b0a08;color:#ece6da;font-family:sans-serif">
<p>This page has moved to <a style="color:#c9a45c" href="%s">%s</a>.</p></body></html>
''' % (title, SITE, to, to, to, title)


page('location.html', redirect('location.html', './#locations', 'Locations'))

# =====================================================================
# Write the pages, their Markdown copies, llms.txt, sitemap and robots.txt
# =====================================================================
seo.write(pages, TOWERS)
with open(os.path.join(OUT, 'site.webmanifest'), 'w') as f:
    json.dump({'name': 'Sithara Properties', 'short_name': 'Sithara', 'start_url': '/', 'display': 'standalone', 'background_color': '#0b0a08', 'theme_color': '#0b0a08',
               'icons': [{'src': 'assets/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'assets/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, f)
print('Built %d pages' % len(pages))
