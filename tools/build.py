#!/usr/bin/env python3
"""Generates the static site in docs/ (served by GitHub Pages at sithara.properties).

Edit the page content below or the shared pieces in parts.py, then run:
    python3 tools/build.py
No dependencies beyond Python 3. Images live in docs/assets/img as <name>-<width>.webp.
"""
import os, json
from parts import *  # noqa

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
                   kind='2, 3 & 4 BHK residences', tags=['22 acres', '11 towers', 'Up to 35 storeys', '1,400 to 2,925 sq.ft.'],
                   blurb='High-rise living beside Hyderabad\'s IT and business hub. Minutes from Microsoft, Infosys, Cyber Towers and Mindspace, with resort-style amenities inside a 22-acre community.'),
    'vessella': dict(file='vessella-woods.html', name='Vessella Woods', loc='Kondapur', dev='Vessella Group',
                     kind='Luxury 4 BHK villas', tags=['4 BHK villas', '82 villas', 'Gated community', 'Ready to move'],
                     blurb='Ready-to-move luxury villas in a private gated community by Vessella Group, minutes from Gachibowli and HITEC City. Space, privacy and prestige in west Hyderabad.'),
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


def art(kind, ratio='', label=''):
    svg = {'sky': skyline_svg, 'villa': villa_svg, 'tower': tower_svg}[kind]()
    return '<div class="frame art %s" role="img" aria-label="%s">%s</div>' % (ratio, label, svg)


def all_projects():
    return (proj_row('ameya', '01', '<div class="frame reveal-img px">%s</div>' % img('ameya-street', 'Jacaranda-lined avenue of triplex villas at Ameya by Tattva', '(max-width:860px) 100vw, 60vw'), badge='Now selling')
            + proj_row('iconia', '02', art('sky', '', 'Illustration of the SMR Vinay Iconia towers'), rev=True, badge='Now selling')
            + proj_row('vessella', '03', art('villa', '', 'Illustration of a Vessella Woods villa'), badge='Now selling')
            + proj_row('orange', '04', art('tower', '', 'Illustration of Orange County, Miyapur'), rev=True, badge='Sold out', cta='See what is available instead'))


# =====================================================================
# Home
# =====================================================================
home_ld = [{'@context': 'https://schema.org', '@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'Sithara Properties', 'publisher': {'@id': SITE + '/#org'}, 'inLanguage': 'en-IN'}]
page('index.html', head(
    'Sithara Properties | Premium Villas & Apartments in Hyderabad',
    'Sithara Properties is a Hyderabad real estate advisory led by Razak Shaik. Explore RERA-registered luxury villas and high-rise homes: Ameya by Tattva, SMR Vinay Iconia and Vessella Woods.',
    'index.html', 'og-home.jpg', home_ld, hero_preload('ameya-street', 'ameya-street-m'), 'Jacaranda-lined avenue at Ameya by Tattva, presented by Sithara Properties')
    + header('index.html') + '''<main id="main">
<section class="hero">
  <div class="bg">%(hero)s</div>
  <div class="wrap">
    <span class="eyebrow fade-up">Hyderabad · Luxury real estate advisory</span>
    <h1 class="h1 lines"><span class="ln"><span>Homes that</span></span><span class="ln"><span>match the life</span></span><span class="ln"><span class="gold it">you've earned.</span></span></h1>
    <p class="lead fade-up d2">A handpicked collection of RERA-registered villas and high-rise residences across Hyderabad's most sought-after corridors, with one trusted advisor from your first visit to your final key.</p>
    <div class="btns fade-up d3"><a class="btn" href="projects.html">Explore projects <span class="arr">→</span></a><a class="btn ghost" href="%(wa_visit)s" target="_blank" rel="noopener">Book a private visit</a></div>
  </div>
  <div class="hero-stats"><div class="wrap">
    <div class="s"><b data-count="4">4</b><small>Handpicked projects</small></div>
    <div class="s"><b><span data-count="100">100</span>%%</b><small>RERA-registered</small></div>
    <div class="s"><b data-count="3">3</b><small>Languages spoken</small></div>
    <div class="s"><b>1</b><small>Dedicated advisor</small></div>
  </div></div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">%(mq)s%(mq)s</div></div>

<section class="sec">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>Sithara Properties</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">A quieter kind of <span class="gold it">luxury.</span></h2>
      <p class="lead" data-r data-d="2">We are not a portal with ten thousand listings. We are a focused advisory that represents a small number of developments we believe in, and we know every one of them in detail: the plans, the facing, the approvals and the neighbourhood.</p>
      <p class="lead" data-r data-d="3">That focus lets us give you straight answers, honest comparisons and a calm, unhurried buying experience. Exactly what a decision of this size deserves.</p>
      <div class="btns" style="margin-top:34px" data-r data-d="4"><a class="link" href="about.html">Meet Razak Shaik <span>→</span></a></div>
    </div>
    <div class="frame r45 reveal-img px outline">%(aerial)s</div>
  </div>
</section>

<section class="sec dark2" id="projects" style="padding-top:calc(var(--sec)*.8)">
  <div class="wrap">
    <div class="head split" style="align-items:end">
      <div><span class="eyebrow" data-r>The collection</span><h2 class="h2" data-r data-d="1">Four addresses.<br><span class="gold it">One standard.</span></h2></div>
      <p class="lead" data-r data-d="2">From triplex villas in an integrated township to sky-high residences beside HITEC City. Each project is RERA-registered and personally vetted by our team.</p>
    </div>
    %(projects)s
  </div>
</section>

<section class="sec" style="padding:0">
  <div class="frame px" style="height:clamp(420px,70vh,760px)">%(pool)s</div>
  <div class="wrap" style="position:relative;margin-top:clamp(-220px,-16vw,-120px)">
    <div class="split" style="align-items:end">
      <div class="price" style="background:rgba(11,10,8,.92)" data-r>
        <small>Featured · Ameya by Tattva</small>
        <b class="gold">₹2.09 Cr<span style="font-size:.4em">*</span></b>
        <p style="color:#cfc7b6;font-size:15px;margin-bottom:22px">Starting price for your own 4 BHK triplex villa on a 267 sq.yd. plot. Base rate ₹6,250/sq.ft.</p>
        <div class="btns"><a class="btn sm" href="ameya-by-tattva.html">Discover Ameya <span class="arr">→</span></a><a class="btn ghost sm" href="%(wa_ameya)s" target="_blank" rel="noopener">Get the price sheet</a></div>
        <p class="note" style="margin-top:18px">*Facing premium, amenities and clubhouse charges, GST, legal, corpus and maintenance are extra. Prices as per the developer's price sheet and subject to change.</p>
      </div>
      <div class="stats" style="border:0">
        <div class="s" style="border:0"><b data-count="116">116</b><small>Exclusive villas</small></div>
        <div class="s"><b data-count="21800">21,800</b><small>Sq.ft. clubhouse</small></div>
      </div>
    </div>
  </div>
</section>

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
        <li>%(ic_shield)s<div><b>RERA-first</b><span>Only registered projects, always</span></div></li>
        <li>%(ic_hand)s<div><b>Developer mandates</b><span>Authorised to sell every project we list</span></div></li>
      </ul>
      <a class="link" href="about.html" data-r>Read Razak's story <span>→</span></a>
    </div>
  </div>
</section>

<section class="sec dark2">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>Why Sithara</span><h2 class="h2" data-r data-d="1">Advice you can <span class="gold it">build on.</span></h2></div>
    <div class="pillars">
      <div class="pillar" data-r><span class="n">i.</span><h3>Curated, not crowded</h3><p>A few outstanding projects, known inside out, so we can recommend what truly suits you.</p>%(ic_compass)s</div>
      <div class="pillar" data-r data-d="1"><span class="n">ii.</span><h3>RERA-registered only</h3><p>Every project we represent is registered with Telangana RERA. We share approval details upfront.</p>%(ic_doc)s</div>
      <div class="pillar" data-r data-d="2"><span class="n">iii.</span><h3>Straight numbers</h3><p>Base price, premiums, charges and taxes laid out clearly, so there are no surprises later.</p>%(ic_key)s</div>
      <div class="pillar" data-r data-d="3"><span class="n">iv.</span><h3>Your language</h3><p>Talk to us in English, Hindi or Telugu, on WhatsApp or in person at the site.</p>%(ic_chat)s</div>
    </div>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>How we work</span><h2 class="h2" data-r data-d="1">Discover. Invest. <span class="it" style="color:var(--gold-d)">Own.</span></h2><p class="lead" data-r data-d="2">Three simple steps, with one advisor beside you the whole way.</p></div>
    <div class="steps">
      <div class="step" data-r><span class="k">01</span><h3>Discover</h3><p>Tell us how you live, your budget and the commute that matters. We shortlist the homes that genuinely fit, with honest pros and cons.</p></div>
      <div class="step" data-r data-d="1"><span class="k">02</span><h3>Invest</h3><p>Private site visits, side-by-side comparisons and transparent pricing, at your pace, with no pressure.</p></div>
      <div class="step" data-r data-d="2"><span class="k">03</span><h3>Own</h3><p>From booking to registration and handover, we stay with you and coordinate with the developer until the keys are in your hand.</p></div>
    </div>
  </div>
</section>

<section class="sec" id="locations">
  <div class="wrap split wide-l">
    <div class="map draw" data-r="fade">%(map)s</div>
    <div>
      <span class="eyebrow" data-r>Locations</span>
      <h2 class="h2" style="margin:22px 0 28px" data-r data-d="1">West Hyderabad's <span class="gold it">growth corridor.</span></h2>
      <ul class="loclist" data-r data-d="2">
        <li><a href="ameya-by-tattva.html"><b>Ameya by Tattva</b></a><span>Patancheru · near ORR Exit 3</span></li>
        <li><a href="smr-vinay-iconia.html"><b>SMR Vinay Iconia</b></a><span>Kondapur · near Gachibowli</span></li>
        <li><a href="vessella-woods.html"><b>Vessella Woods</b></a><span>Kondapur</span></li>
        <li><a href="orange-county-miyapur.html"><b>Orange County</b></a><span>Miyapur · sold out</span></li>
      </ul>
    </div>
  </div>
</section>

%(enq)s
</main>
''' % dict(hero=hero_pic('ameya-street', 'ameya-street-m', 'Jacaranda-lined avenue of triplex villas at Ameya by Tattva, Hyderabad'),
           wa_visit=wa('Hello Sithara Properties, I would like to book a private site visit.'),
           wa_ameya=wa('Hello Sithara Properties, please share the latest price sheet for Ameya by Tattva.'),
           mq=''.join('<span>%s</span>' % s for s in ['Discover', 'Invest', 'Own', 'Kondapur', 'Patancheru', 'Miyapur', 'Gachibowli', 'Financial District', 'HITEC City']),
           aerial=img('ameya-aerial', 'Aerial view of the Ameya villa community surrounded by greenery', '(max-width:960px) 100vw, 45vw'),
           pool=img('ameya-pool', 'Swimming pool and landscaped deck at the Ameya clubhouse', '100vw'),
           projects=all_projects(), map=map_svg(), enq=enquiry(),
           ic_edu=icon('edu'), ic_cloud=icon('cloud'), ic_shield=icon('shield'), ic_hand=icon('hand'),
           ic_compass=icon('compass'), ic_doc=icon('doc'), ic_key=icon('key'), ic_chat=icon('chat'))
    + footer())

# =====================================================================
# Projects index
# =====================================================================
cmp_rows = [
    ('ameya', 'Patancheru (Sansa County)', '4 BHK triplex villas', '3,335 to 3,424 sq.ft.', 'Now selling'),
    ('iconia', 'Kondapur', '2, 3 & 4 BHK apartments', '1,400 to 2,925 sq.ft.', 'Now selling'),
    ('vessella', 'Kondapur', '4 BHK villas', '', 'Ready to move'),
    ('orange', 'Miyapur', 'Residences', '', 'Sold out'),
]
cmp = ''.join('<tr><td><a href="%s"><b style="font:500 21px var(--serif)">%s</b></a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (P[k]['file'], P[k]['name'], a, b, c or '—', s) for k, a, b, c, s in cmp_rows)
items_ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Projects represented by Sithara Properties', 'itemListElement': [
    {'@type': 'ListItem', 'position': i + 1, 'url': SITE + '/' + P[k]['file'], 'name': P[k]['name']} for i, k in enumerate(['ameya', 'iconia', 'vessella', 'orange'])]}
page('projects.html', head('Projects in Hyderabad | Villas & Apartments | Sithara Properties',
                           'Compare the RERA-registered projects Sithara Properties represents in Hyderabad: Ameya by Tattva villas in Patancheru, SMR Vinay Iconia in Kondapur and Vessella Woods.',
                           'projects.html', 'og-home.jpg', [items_ld, breadcrumb_ld([('projects.html', 'Projects')])])
     + header('projects.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Our projects</span>
    <h1 class="h1 lines" style="margin-top:22px"><span class="ln"><span>The collection,</span></span><span class="ln"><span class="gold it">in full.</span></span></h1>
    <p class="lead fade-up d2" style="margin-top:24px">Three projects now selling and one that has sold out. Every one RERA-registered, every one visited and vetted by our team.</p>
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
ameya_ld = {'@context': 'https://schema.org', '@type': 'GatedResidenceCommunity', '@id': SITE + '/ameya-by-tattva.html#project', 'name': 'Ameya by Tattva',
            'description': '116 exclusive 4 BHK triplex villas on 11.98 acres inside Sansa County integrated township, Patancheru, Hyderabad. TS RERA P01100011014.',
            'url': SITE + '/ameya-by-tattva.html', 'image': [SITE + '/' + big('ameya-street'), SITE + '/' + big('ameya-gate'), SITE + '/' + big('ameya-aerial')],
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Sansa County', 'addressLocality': 'Patancheru, Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
            'numberOfAccommodationUnits': 116, 'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for _, n in club[:8]],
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


page('ameya-by-tattva.html', head('Ameya by Tattva | 4 BHK Triplex Villas, Patancheru, Hyderabad | Sithara Properties',
                                  'Ameya by Tattva: 116 exclusive 4 BHK triplex villas on 267 sq.yd. plots inside Sansa County, Patancheru. 21,800+ sq.ft. clubhouse, 2,100 sq.yd. central park. From ₹2.09 Cr*. TS RERA P01100011014.',
                                  'ameya-by-tattva.html', 'og-ameya.jpg', [ameya_ld, breadcrumb_ld([('projects.html', 'Projects'), ('ameya-by-tattva.html', 'Ameya by Tattva')])],
                                  hero_preload('ameya-gate', 'ameya-gate-m'), 'The Ameya by Tattva gateway at sunset')
     + header('projects.html') + '''<main id="main">
<section class="hero sub">
  <div class="bg">%(hero)s</div>
  <div class="wrap">
    %(crumbs)s
    <span class="eyebrow fade-up">By Tattva Developers · Sansa County, Patancheru</span>
    <h1 class="h1 lines"><span class="ln"><span>The garden</span></span><span class="ln"><span class="gold it">within the grove.</span></span></h1>
    <p class="lead fade-up d2">116 exclusive 4 BHK triplex villas, set inside Hyderabad's first and largest integrated township.</p>
    <div class="btns fade-up d3"><a class="btn" href="#enquire">Book a private visit <span class="arr">→</span></a><a class="btn ghost" href="#plans">See floor plans</a></div>
  </div>
</section>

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

<section class="sec">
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

<section class="sec">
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

<section class="sec dark2">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>Gallery</span><h2 class="h2" data-r data-d="1">Life at <span class="gold it">Ameya</span></h2></div>
    <div class="mosaic" data-gallery>%(mosaic)s</div>
    <p class="note center" style="margin-top:18px">All images are artistic impressions from the developer's brochure.</p>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div>
        <span class="eyebrow" data-r>Location</span>
        <h2 class="h2" style="margin:22px 0 22px" data-r data-d="1">Nature at heart. <span class="it" style="color:var(--gold-d)">Convenience all around.</span></h2>
        <p class="lead" data-r data-d="2">Set amid nature's calm in Sansa County, Patancheru, with the city never too far away. The township itself brings a convention centre, schools, a sports centre, a temple, a market and a shopping centre close to home.</p>
        <div data-gallery data-r data-d="3" style="margin-top:30px"><a href="%(loc_big)s" data-lb data-cap="Ameya location map (not to scale)" class="frame r32" style="display:block;cursor:zoom-in;background:#fff">%(locimg)s</a></div>
        <p class="note" style="margin-top:12px">Travel times as per Google Maps. Map not to scale.</p>
      </div>
      <div data-r data-d="2"><table class="times">%(conn)s</table></div>
    </div>
  </div>
</section>

<section class="sec light">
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

%(enq)s
</main>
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
           conn=''.join('<tr><th colspan="2">%s</th></tr>' % g + ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows) for g, rows in conn),
           specs=''.join('<details%s><summary>%s</summary><div class="body"><ul>%s</ul></div></details>' % (' open' if i == 0 else '', t, ''.join('<li>%s</li>' % x for x in xs)) for i, (t, xs) in enumerate(specs)),
           enq=enquiry('Visit Ameya with us', None, 'Ameya by Tattva', 'ameya-gate'))
     + footer())

# =====================================================================
# SMR Vinay Iconia
# =====================================================================
iconia_ld = {'@context': 'https://schema.org', '@type': 'ApartmentComplex', '@id': SITE + '/smr-vinay-iconia.html#project', 'name': 'SMR Vinay Iconia',
             'description': '2, 3 and 4 BHK high-rise apartments across 11 towers on 22 acres in Kondapur, near Gachibowli, Hyderabad, by SMR Holdings.',
             'url': SITE + '/smr-vinay-iconia.html', 'image': SITE + '/assets/og/og-iconia.jpg',
             'address': {'@type': 'PostalAddress', 'streetAddress': 'Botanical Garden Road', 'addressLocality': 'Kondapur, Hyderabad', 'postalCode': '500084', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
             'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for n in ['Swimming pool', 'Amphitheatre', 'Tennis court', 'Basketball court', 'Spa & salon', 'Gym', 'Yoga', 'Cricket ground', 'Library']]}
ic_amen = [('pool', 'Swimming pool'), ('amph', 'Amphitheatre'), ('court', 'Tennis & basketball'), ('spa', 'Spa & salon'), ('gym', 'Gym & yoga'), ('cricket', 'Cricket ground'), ('book', 'Library'), ('shield', '24x7 security')]
page('smr-vinay-iconia.html', head('SMR Vinay Iconia, Kondapur | 2, 3 & 4 BHK Apartments | Sithara Properties',
                                   'SMR Vinay Iconia in Kondapur near Gachibowli: 2, 3 & 4 BHK high-rise apartments from 1,400 to 2,925 sq.ft. across 11 towers on 22 acres, minutes from HITEC City. Book a site visit with Sithara Properties.',
                                   'smr-vinay-iconia.html', 'og-iconia.jpg', [iconia_ld, breadcrumb_ld([('projects.html', 'Projects'), ('smr-vinay-iconia.html', 'SMR Vinay Iconia')])], None, 'SMR Vinay Iconia, Kondapur')
     + header('projects.html') + '''<main id="main">
<section class="hero sub">
  <div class="bg art in" style="position:absolute">%(sky)s</div>
  <div class="wrap">
    %(crumbs)s
    <span class="eyebrow fade-up">By SMR Holdings · Kondapur, near Gachibowli</span>
    <h1 class="h1 lines"><span class="ln"><span>Rise above</span></span><span class="ln"><span class="gold it">the city.</span></span></h1>
    <p class="lead fade-up d2">Premium 2, 3 and 4 BHK residences beside Hyderabad's IT and business hub.</p>
    <div class="btns fade-up d3"><a class="btn" href="#enquire">Book a private visit <span class="arr">→</span></a><a class="btn ghost" href="%(wa_plans)s" target="_blank" rel="noopener">Ask for floor plans</a></div>
  </div>
</section>

<section class="sec tight dark2"><div class="wrap"><div class="stats">
  <div class="s"><b data-count="22">22</b><small>Acres</small></div>
  <div class="s"><b data-count="11">11</b><small>Towers</small></div>
  <div class="s"><b><span style="font-size:.45em">UP TO </span><span data-count="35">35</span></b><small>Storeys</small></div>
  <div class="s"><b data-count="2925">2,925</b><small>Sq.ft. 4 BHK</small></div>
</div></div></section>

<section class="sec">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>The address</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">The best of Hyderabad, <span class="gold it">all around you.</span></h2>
      <p class="lead" data-r data-d="2">SMR Vinay Iconia is a landmark high-rise community on Botanical Garden Road in Kondapur. Spread across 22 acres with 11 towers rising up to 35 storeys, it puts Hyderabad's biggest employers, best schools and finest hospitals within minutes of your front door.</p>
      <p class="lead" data-r data-d="3">Inside, an expansive set of amenities means you rarely need to leave: a pool, amphitheatre, courts, spa, gym, cricket ground and library.</p>
      <dl class="facts" style="margin-top:34px" data-r data-d="4">
        <div><dt>Developer</dt><dd>SMR Holdings</dd></div><div><dt>Homes</dt><dd>2, 3 &amp; 4 BHK</dd></div>
        <div><dt>Sizes</dt><dd>1,400 to 2,925 sq.ft.</dd></div><div><dt>Location</dt><dd>Kondapur</dd></div>
      </dl>
    </div>
    <div class="frame r45 art outline" role="img" aria-label="Illustration of the Iconia towers at night">%(sky2)s</div>
  </div>
</section>

<section class="sec dark2">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>Neighbourhood</span><h2 class="h2" data-r data-d="1">Everything that matters, <span class="gold it">minutes away.</span></h2></div>
    <div class="nearby" data-r data-d="2">
      <div>%(i_work)s<h4>Work</h4><p>Microsoft · Infosys · Wipro · Cyber Towers · Raheja Mindspace</p></div>
      <div>%(i_edu)s<h4>Education</h4><p>ISB · Oakridge · DPS · Meridian</p></div>
      <div>%(i_health)s<h4>Healthcare</h4><p>Continental · KIMS · Apollo</p></div>
      <div>%(i_leis)s<h4>Leisure</h4><p>Inorbit Mall · Westin · Trident · Novotel</p></div>
    </div>
    <p class="note center" style="margin-top:18px">Landmarks as listed by the developer.</p>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="head"><span class="eyebrow" data-r>Amenities</span><h2 class="h2" data-r data-d="1">A resort, <span class="it" style="color:var(--gold-d)">at home.</span></h2></div>
    <div class="amen" data-r>%(amen)s</div>
    <p class="note" style="margin-top:18px">Configurations subject to availability. Ask us for current inventory, floor plans and pricing.</p>
  </div>
</section>

%(enq)s
</main>
''' % dict(sky=skyline_svg(), sky2=skyline_svg(), crumbs=crumbs([('projects.html', 'Projects'), (None, 'SMR Vinay Iconia')]),
           wa_plans=wa('Hello Sithara Properties, please share floor plans and availability for SMR Vinay Iconia.'),
           i_work=icon('work'), i_edu=icon('edu'), i_health=icon('health'), i_leis=icon('leisure'),
           amen=''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in ic_amen),
           enq=enquiry('Visit Iconia with us', None, 'SMR Vinay Iconia'))
     + footer())

# =====================================================================
# Vessella Woods
# =====================================================================
ves_ld = {'@context': 'https://schema.org', '@type': 'GatedResidenceCommunity', '@id': SITE + '/vessella-woods.html#project', 'name': 'Vessella Woods',
          'description': 'Ready-to-move luxury 4 BHK villas in a gated community by Vessella Group in Kondapur, Hyderabad, with a clubhouse, swimming pool and sports courts. TS RERA P02400000018.',
          'url': SITE + '/vessella-woods.html', 'image': SITE + '/assets/og/og-vessella.jpg',
          'address': {'@type': 'PostalAddress', 'addressLocality': 'Kondapur, Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
          'numberOfAccommodationUnits': 82,
          'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for n in ['Clubhouse', 'Swimming pool', 'Gym', 'Tennis court', 'Basketball court', 'Squash', 'Children\'s play area', 'Jogging track', 'Spa', 'Library']]}
ves_amen = [('club', 'Clubhouse'), ('pool', 'Swimming pool'), ('gym', 'Gym'), ('court', 'Tennis & basketball'), ('games', 'Squash & indoor games'), ('kids', 'Children\'s play area'), ('run', 'Jogging & cycling track'), ('spa', 'Spa'), ('yoga', 'Yoga'), ('book', 'Library & reading room'), ('cafe', 'Café'), ('shield', 'Gated, 24x7 security')]
page('vessella-woods.html', head('Vessella Woods, Kondapur | Luxury 4 BHK Villas | Sithara Properties',
                                 'Vessella Woods by Vessella Group: ready-to-move luxury 4 BHK villas in a gated community in Kondapur, Hyderabad, minutes from Gachibowli and HITEC City. TS RERA P02400000018.',
                                 'vessella-woods.html', 'og-vessella.jpg', [ves_ld, breadcrumb_ld([('projects.html', 'Projects'), ('vessella-woods.html', 'Vessella Woods')])], None, 'Vessella Woods villas, Kondapur')
     + header('projects.html') + '''<main id="main">
<section class="hero sub">
  <div class="bg art in" style="position:absolute">%(villa)s</div>
  <div class="wrap">
    %(crumbs)s
    <span class="eyebrow fade-up">By Vessella Group · Kondapur</span>
    <h1 class="h1 lines"><span class="ln"><span>A villa in</span></span><span class="ln"><span class="gold it">the heart of it all.</span></span></h1>
    <p class="lead fade-up d2">Ready-to-move luxury 4 BHK villas in a private gated community, minutes from Gachibowli and HITEC City.</p>
    <div class="btns fade-up d3"><a class="btn" href="#enquire">Book a private visit <span class="arr">→</span></a><a class="btn ghost" href="%(wa_br)s" target="_blank" rel="noopener">Ask for available villas</a></div>
  </div>
</section>

<section class="sec tight dark2"><div class="wrap"><div class="stats">
  <div class="s"><b>4 BHK</b><small>Luxury villas</small></div>
  <div class="s"><b data-count="82">82</b><small>Villas in all</small></div>
  <div class="s"><b>Ready</b><small>To move in</small></div>
  <div class="s"><b>Kondapur</b><small>West Hyderabad</small></div>
</div></div></section>

<section class="sec">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-r>The address</span>
      <h2 class="h2" style="margin:22px 0 26px" data-r data-d="1">Space. Privacy. <span class="gold it">Prestige.</span></h2>
      <p class="lead" data-r data-d="2">Vessella Woods is a gated community of independent luxury villas by Vessella Group, one of west Hyderabad's best-known villa developers. Every home is a generous 4 BHK with room for family, guests and the life you have planned, and the community is complete and ready to move in.</p>
      <p class="lead" data-r data-d="3">Kondapur puts you in the middle of Hyderabad's most connected corridor, close to Gachibowli, HITEC City, the Financial District and the city's best schools and hospitals, while the community itself stays green and quiet.</p>
      <dl class="facts" style="margin-top:34px" data-r data-d="4">
        <div><dt>Developer</dt><dd>Vessella Group</dd></div><div><dt>Homes</dt><dd>4 BHK villas</dd></div>
        <div><dt>Status</dt><dd>Ready to move</dd></div><div><dt>TS RERA</dt><dd>P02400000018</dd></div>
      </dl>
    </div>
    <div class="frame r45 art outline" role="img" aria-label="Illustration of a Vessella Woods villa">%(villa2)s</div>
  </div>
</section>

<section class="sec light ivory">
  <div class="wrap">
    <div class="head"><span class="eyebrow" data-r>Amenities</span><h2 class="h2" data-r data-d="1">Everything for <span class="it" style="color:var(--gold-d)">everyday well-being.</span></h2></div>
    <div class="amen" data-r>%(amen)s</div>
    <p class="note" style="margin-top:18px">Illustrations for representation only. Ask us for current availability, plans and pricing.</p>
  </div>
</section>

%(enq)s
</main>
''' % dict(villa=villa_svg(), villa2=villa_svg(), crumbs=crumbs([('projects.html', 'Projects'), (None, 'Vessella Woods')]),
           wa_br=wa('Hello Sithara Properties, please share the available villas and pricing at Vessella Woods.'),
           amen=''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in ves_amen),
           enq=enquiry('Visit Vessella Woods with us', None, 'Vessella Woods'))
     + footer())

# =====================================================================
# Orange County (sold out)
# =====================================================================
page('orange-county-miyapur.html', head('Orange County, Miyapur | Sold Out | Sithara Properties',
                                        'Orange County in Miyapur, Hyderabad is fully sold out. Explore the projects Sithara Properties is selling now: Ameya by Tattva, SMR Vinay Iconia and Vessella Woods.',
                                        'orange-county-miyapur.html', 'og-home.jpg', [breadcrumb_ld([('projects.html', 'Projects'), ('orange-county-miyapur.html', 'Orange County')])])
     + header('projects.html') + '''<main id="main">
<section class="hero sub">
  <div class="bg art in" style="position:absolute;opacity:.7">%s</div>
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Miyapur, Hyderabad</span>
    <h1 class="h1 lines"><span class="ln"><span>Orange County.</span></span><span class="ln"><span class="gold it">Sold out.</span></span></h1>
    <p class="lead fade-up d2">Every home here has found its owner. Thank you to the families who trusted us. If you were looking in this part of the city, we would be glad to show you what is available now.</p>
    <div class="btns fade-up d3"><a class="btn" href="projects.html">See projects selling now <span class="arr">→</span></a></div>
  </div>
</section>
<section class="sec dark2"><div class="wrap">
  <div class="head"><span class="eyebrow" data-r>Selling now</span><h2 class="h2" data-r data-d="1">You may also like</h2></div>
  %s
</div></section>
%s
</main>
''' % (tower_svg(), crumbs([('projects.html', 'Projects'), (None, 'Orange County')]),
       proj_row('iconia', '01', art('sky', '', 'Illustration of the SMR Vinay Iconia towers'), badge='Now selling')
       + proj_row('ameya', '02', '<div class="frame reveal-img px">%s</div>' % img('ameya-street', 'Avenue at Ameya by Tattva', '(max-width:860px) 100vw, 60vw'), rev=True, badge='Now selling'),
       enquiry('Find your next home', 'Tell us what you loved about Miyapur and we will suggest the closest match from the projects we are selling now.'))
     + footer())

# =====================================================================
# About
# =====================================================================
razak_ld = {'@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/about.html#razak', 'name': 'Razak Shaik', 'jobTitle': 'Founder & Principal Advisor',
            'worksFor': {'@id': SITE + '/#org'}, 'description': 'Founder of Sithara Properties, Hyderabad. Master\'s degree in Dallas, Texas; former Salesforce professional; years of experience in marketing and Indian real estate.',
            'knowsAbout': ['Hyderabad real estate', 'Luxury villas', 'Residential property investment', 'Marketing'], 'knowsLanguage': ['en', 'hi', 'te'],
            'homeLocation': {'@type': 'City', 'name': 'Hyderabad'}}
page('about.html', head('About Razak Shaik & Sithara Properties | Hyderabad Real Estate Advisor',
                        'Meet Razak Shaik, founder of Sithara Properties. US-educated in Dallas and formerly with Salesforce, Razak brings global discipline and local insight to buying premium homes in Hyderabad.',
                        'about.html', 'og-about.jpg', [razak_ld, breadcrumb_ld([('about.html', 'About')])], None, 'Razak Shaik, founder of Sithara Properties')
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
page('gallery.html', head('Gallery | Ameya by Tattva Villas & Amenities | Sithara Properties',
                          'Browse renders of Ameya by Tattva: the gateway, jacaranda avenues, east and west-facing triplex villas, clubhouse, pool, gym, yoga studio and master plan.',
                          'gallery.html', 'og-ameya.jpg', [breadcrumb_ld([('gallery.html', 'Gallery')])])
     + header('gallery.html') + '''<main id="main">
<section class="hero short">
  <div class="wrap">
    %s
    <span class="eyebrow fade-up">Gallery</span>
    <h1 class="h1 lines" style="margin-top:22px"><span class="ln"><span>A closer</span></span><span class="ln"><span class="gold it">look.</span></span></h1>
    <p class="lead fade-up d2" style="margin-top:22px">Renders from Ameya by Tattva. Tap any image to view it full screen.</p>
  </div>
</section>
<section class="sec" style="padding-top:10px"><div class="wrap">
  <div class="mosaic" data-gallery>%s</div>
  <p class="note center" style="margin-top:18px">All images are artistic impressions provided by the developer.</p>
</div></section>
<section class="sec dark2"><div class="wrap">
  <div class="head"><span class="eyebrow" data-r>More projects</span><h2 class="h2" data-r data-d="1">Iconia &amp; Vessella Woods</h2><p class="lead" data-r data-d="2">Photo galleries for these projects are coming soon. Ask us for the latest renders and site photos on WhatsApp.</p></div>
  <div class="grid g2">
    <a href="smr-vinay-iconia.html" class="frame r169 art" aria-label="SMR Vinay Iconia">%s<span class="cap">SMR Vinay Iconia · illustration</span></a>
    <a href="vessella-woods.html" class="frame r169 art" aria-label="Vessella Woods">%s<span class="cap">Vessella Woods · illustration</span></a>
  </div>
</div></section>
</main>
''' % (crumbs([(None, 'Gallery')]),
       ''.join('<a href="%s" data-lb data-cap="%s" class="%s">%s</a>' % (big(n), c, cls, img(n, 'Ameya by Tattva: ' + c, '(max-width:760px) 50vw, 40vw')) for (n, c), cls in zip(all_g, classes)),
       skyline_svg(), villa_svg())
     + footer())

# =====================================================================
# Contact
# =====================================================================
page('contact.html', head('Contact Sithara Properties | Book a Site Visit in Hyderabad',
                          'Call or WhatsApp Sithara Properties on +91 77024 00616 to book a private site visit in Hyderabad. We speak English, Hindi and Telugu.',
                          'contact.html', 'og-home.jpg', [breadcrumb_ld([('contact.html', 'Contact')])])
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
<h2>Your enquiries and privacy</h2><ul><li>The enquiry form does not store your details on this website. It opens WhatsApp with a pre-filled message, which you choose to send.</li><li>We use the name, phone number and message you share only to reply to your enquiry and arrange site visits.</li><li>We do not sell your personal information.</li><li>To ask us to delete the details you shared, email <a href="mailto:%s">%s</a>.</li></ul>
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
<link rel="canonical" href="%s/%s"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url=%s">
<script>location.replace('%s'+location.hash)</script></head><body style="background:#0b0a08;color:#ece6da;font-family:sans-serif">
<p>This page has moved to <a style="color:#c9a45c" href="%s">%s</a>.</p></body></html>
''' % (title, SITE, to, to, to, to, title)


page('location.html', redirect('location.html', 'index.html#locations', 'Locations'))

# =====================================================================
# Write everything + sitemap
# =====================================================================
for path, html in pages.items():
    with open(os.path.join(OUT, path), 'w', encoding='utf-8') as f:
        f.write(html)

sm = [('', '1.0'), ('projects.html', '0.9'), ('ameya-by-tattva.html', '0.9'), ('smr-vinay-iconia.html', '0.9'), ('vessella-woods.html', '0.9'),
      ('about.html', '0.8'), ('gallery.html', '0.6'), ('contact.html', '0.7'), ('orange-county-miyapur.html', '0.4'), ('privacy-terms.html', '0.2')]
import datetime
today = datetime.date.today().isoformat()
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p, pr in sm:
        f.write('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (SITE, p, today, pr))
    f.write('</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
with open(os.path.join(OUT, 'site.webmanifest'), 'w') as f:
    json.dump({'name': 'Sithara Properties', 'short_name': 'Sithara', 'start_url': '/', 'display': 'standalone', 'background_color': '#0b0a08', 'theme_color': '#0b0a08',
               'icons': [{'src': 'assets/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'assets/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, f)
print('Built %d pages' % len(pages))
