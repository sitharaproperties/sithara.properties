"""Interactive pieces shared by the pages: project identities, home hero, home finder,
commute map, floor-plan explorer, day/dusk slider, chapter navigation and page endings."""
import json, math, os
from html import escape
from parts import SITE, PHONE, WA_SVG, img, big, variants, icon, wa  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, 'data', name), encoding='utf-8') as f:
        return json.load(f)


STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0c.9 7.2 4.8 11.1 12 12-7.2.9-11.1 4.8-12 12-.9-7.2-4.8-11.1-12-12C7.2 11.1 11.1 7.2 12 0z"/></svg>'

# One word, one number and one picture per project, repeated everywhere so they stick.
WORLDS = [
    dict(key='ameya', word='Garden', file='ameya-by-tattva.html', name='Ameya by Tattva', place='Patancheru', img='ameya-street', mob='ameya-street-m',
         alt='Jacaranda-lined avenue of triplex villas at Ameya by Tattva', kind='4 BHK triplex villas', price='From ₹2.09 Cr*', status='Now selling',
         num='116', unit='villas', line='A hundred and sixteen families around one great park. That is the whole neighbourhood.',
         facts=[('Home', '4 BHK triplex villa'), ('Size', '3,335 to 3,424 sq.ft.'), ('Plot', '267 sq.yd. onwards'), ('Price', 'From ₹2.09 Cr*')]),
    dict(key='iconia', word='Skyline', file='smr-vinay-iconia.html', name='SMR Vinay Iconia', place='Kondapur', img='iconia-night', mob='iconia-night-m',
         alt='The eleven towers of SMR Vinay Iconia lit up at night', kind='2, 3 &amp; 4 BHK apartments', price='From ₹1.23 Cr*', status='Now selling',
         num='11', unit='towers', line='Eleven towers on 22 acres, with a cricket ground, a temple and the city lights below.',
         facts=[('Home', '2, 3 &amp; 4 BHK apartment'), ('Size', '1,360 to 3,550 sq.ft.'), ('Height', 'Up to 35 storeys'), ('Price', 'From ₹1.23 Cr*')]),
    dict(key='vessella', word='Woods', file='vessella-woods.html', name='Vessella Woods', place='Kondapur', img='vessella-sunset', mob='vessella-sunset-m',
         alt='An east-facing Vessella Woods villa at sunset', kind='Ready 4 BHK villas', price='Price on request', status='Ready to move',
         num='82', unit='villas', line='Eighty-two finished villas among the trees, ten minutes from everything you moved here for.',
         facts=[('Home', '4 BHK villa, G+2'), ('Size', '3,243 to 4,467 sq.ft.'), ('Plot', '228 to 340 sq.yd.'), ('Price', 'On request')]),
]
WORLDS[2]['line'] = 'Eighty-two finished villas, grown-in gardens and a clubhouse already in use. Nothing left to imagine.'
BY = {w['key']: w for w in WORLDS}


def _json(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


# ---------- Home hero ----------
def _layer(w, first):
    v = variants(w['img']); m = variants(w['mob'])
    ds = ', '.join('assets/img/%s %dw' % (f, wd) for wd, f in v)
    ms = ', '.join('assets/img/%s %dw' % (f, wd) for wd, f in m)
    if first:
        return '<div class="wl on" data-w="%s"><picture><source media="(max-width: 760px)" srcset="%s" sizes="100vw"><img src="assets/img/%s" srcset="%s" sizes="100vw" alt="%s" fetchpriority="high" width="1920" height="1080"></picture></div>' % (w['key'], ms, v[0][1], ds, w['alt'])
    return '<div class="wl" data-w="%s"><picture><source media="(max-width: 760px)" data-srcset="%s" sizes="100vw"><img data-src="assets/img/%s" data-srcset="%s" sizes="100vw" alt="%s" width="1920" height="1080"></picture></div>' % (w['key'], ms, v[0][1], ds, w['alt'])


def hero_worlds():
    layers = ''.join(_layer(w, i == 0) for i, w in enumerate(WORLDS))
    words = ''.join('<span class="ww%s" data-w="%s">%s</span>' % (' on' if i == 0 else '', w['key'], w['word']) for i, w in enumerate(WORLDS))
    doors = ''.join('''<button type="button" class="door%s" data-w="%s" data-href="%s" data-name="%s" aria-pressed="%s">
      <i class="bar"><b></b></i><span class="dw">The %s</span><span class="dn">%s</span><span class="dp">%s <em>%s</em></span></button>''' % (
        ' on' if i == 0 else '', w['key'], w['file'], w['name'], 'true' if i == 0 else 'false', w['word'], w['name'], w['place'], w['price']) for i, w in enumerate(WORLDS))
    f = WORLDS[0]
    return '''<section class="hero worlds" data-worlds aria-label="Three ways to live in Hyderabad">
  <div class="bg stage">%s<div class="seam"></div></div>
  <div class="wrap">
    <a class="resume" hidden href="#"><span>Welcome back</span> <b></b> →</a>
    <h1 class="wh"><span class="sr">Live in the garden, the skyline or the woods. Premium homes in Hyderabad.</span><span aria-hidden="true"><span class="w1 fade-up">Live in the</span><span class="wword">%s</span></span></h1>
    <p class="lead fade-up d2">Three remarkable homes in west Hyderabad, and one advisor who knows every plan, facing and price by heart.</p>
    <div class="btns fade-up d3"><a class="btn wgo" href="%s"><span class="wgs">Step inside </span><span class="wgn">%s</span> <span class="arr">→</span></a><a class="btn ghost" href="#find">Help me choose</a></div>
  </div>
  <div class="doors"><div class="wrap">%s</div></div>
</section>''' % (layers, words, f['file'], f['name'], doors)


# ---------- Home: stacked project cards ----------
def stack():
    out = ''
    for i, w in enumerate(WORLDS):
        facts = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in w['facts'])
        out += '''<article class="wcard" style="--i:%d">
  <div class="wbg" data-vt>%s</div>
  <div class="winfo">
    <div class="wtop"><span class="badge%s" style="position:static">%s</span><span class="wplace">%s</span></div>
    <div class="wmid"><h3><a href="%s"><small>The %s</small>%s</a></h3>
      <p class="wline"><b>%s</b> %s</p></div>
    <dl class="wfacts">%s</dl>
    <div class="btns"><a class="btn sm" href="%s" data-vtlink>Explore %s <span class="arr">→</span></a></div>
  </div>
</article>''' % (i, img(w['img'], w['alt'], '(max-width:1240px) 100vw, 1240px'), ' live' if w['status'] == 'Now selling' else '', w['status'], w['place'],
                 w['file'], w['word'], w['name'], w['num'] + ' ' + w['unit'] + '.', w['line'], facts, w['file'], w['name'])
    return '<div class="stack">%s</div>' % out


# ---------- Home finder ----------
FIND_Q = [
    ('home', 'What should your front door open onto?', [('villa', 'My own garden and gate'), ('tower', 'A view over the city'), ('any', 'Show me both')]),
    ('work', 'Where does most of your week happen?', [('it', 'HITEC City, Gachibowli or the Financial District'), ('west', 'Patancheru, Miyapur or the outer west'), ('home', 'Mostly at home')]),
    ('budget', 'What feels comfortable?', [('low', 'Up to ₹2 Cr'), ('mid', '₹2 Cr to ₹5 Cr'), ('high', 'Above ₹5 Cr')]),
]


def finder():
    steps = ''
    for i, (k, q, opts) in enumerate(FIND_Q):
        steps += '<fieldset class="fq%s" data-q="%s"%s><legend><i>%d of 3</i>%s</legend><div class="fopts">%s</div></fieldset>' % (
            ' on' if i == 0 else '', k, '' if i == 0 else ' hidden', i + 1, q, ''.join('<button type="button" data-v="%s">%s</button>' % o for o in opts))
    data = {w['key']: dict(word=w['word'], name=w['name'], file=w['file'], place=w['place'], price=w['price'], img=big(w['img']) if len(variants(w['img'])) == 1 else 'assets/img/' + variants(w['img'])[0][1]) for w in WORLDS}
    return '''<section class="sec find" id="find" aria-labelledby="find-h">
  <div class="wrap">
    <div class="head center"><span class="eyebrow c" data-r>Find your home</span><h2 class="h2" id="find-h" data-r data-d="1">Three questions. <span class="gold it">One address.</span></h2></div>
    <div class="finder" data-finder data-r data-d="2">
      <div class="fprog" aria-hidden="true"><i></i><i></i><i></i>%s</div>
      %s
      <div class="fres" hidden tabindex="-1" aria-live="polite"></div>
    </div>
    <noscript><p class="lead center">Tell us your budget and the commute that matters on <a class="gold" href="%s">WhatsApp</a> and we will suggest the closest match.</p></noscript>
    <script type="application/json" id="find-data">%s</script>
  </div>
</section>''' % (STAR, steps, wa('Hello Sithara Properties, please help me choose a home.'), _json(data))


# ---------- Commute map (true positions, real road routes) ----------
LON0, LON1, LAT0, LAT1 = 78.245, 78.412, 17.402, 17.612
MW = 640
_k = MW / ((LON1 - LON0) * math.cos(math.radians(17.5)))
MH = round((LAT1 - LAT0) * _k)


def _xy(lon, lat):
    return round((lon - LON0) * math.cos(math.radians(17.5)) * _k, 1), round((LAT1 - lat) * _k, 1)


DEST = ['hitec', 'gachi', 'fin', 'micro', 'inorbit', 'amb', 'metro']


def km(o, d):
    return round(load('routes.json')['routes'][o + '|' + d]['km'])


def commute():
    R = load('routes.json')
    faint, live, pins, dests = '', '', '', ''
    for d in DEST:
        for w in WORLDS:
            pts = [_xy(*p) for p in R['routes'][w['key'] + '|' + d]['line']]
            path = 'M' + 'L'.join('%s %s' % p for p in pts)
            faint += '<path d="%s"/>' % path
            live += '<path class="rt" data-d="%s" data-o="%s" pathLength="1" d="%s"/>' % (d, w['key'], path)
        n, la, lo = R['dest'][d]
        x, y = _xy(lo, la)
        lab = {'hitec': (12, -8, 'start'), 'inorbit': (12, 16, 'start'), 'amb': (12, -6, 'start'), 'metro': (12, 4, 'start'), 'gachi': (12, 5, 'start'), 'micro': (-12, 6, 'end'), 'fin': (12, 8, 'start')}[d]
        dests += '<g class="dst" data-d="%s"><circle cx="%s" cy="%s" r="4"/><text x="%s" y="%s" text-anchor="%s">%s</text></g>' % (d, x, y, x + lab[0], y + lab[1], lab[2], n)
    off = {'ameya': (18, -6, 'start'), 'iconia': (-18, 6, 'end'), 'vessella': (-18, -4, 'end')}
    for w in WORLDS:
        la, lo = R['origins'][w['key']]
        x, y = _xy(lo, la); ox, oy, an = off[w['key']]
        pins += '<a href="%s" class="mst" aria-label="%s, %s"><g transform="translate(%s %s)"><circle class="pulse" r="10"/><path d="M0-13c1 7.8 5.2 12 13 13-7.8 1-12 5.2-13 13-1-7.8-5.2-12-13-13C-5.2-1-1-5.2 0-13z"/></g><text class="pl" x="%s" y="%s" text-anchor="%s">The %s</text><text class="ps" x="%s" y="%s" text-anchor="%s">%s</text></a>' % (
            w['file'], w['name'], w['place'], x, y, x + ox, y + oy, an, w['word'], x + ox, y + oy + 17, an, w['name'])
    chips = ''.join('<button type="button" data-d="%s" aria-pressed="%s">%s</button>' % (d, 'true' if d == 'hitec' else 'false', R['dest'][d][0]) for d in DEST)
    rows = ''.join('<li data-o="%s"><a href="%s"><b>The %s</b><small>%s</small></a><i><s></s></i><span><b>%d</b> km</span></li>' % (w['key'], w['file'], w['word'], w['name'], km(w['key'], 'hitec')) for w in WORLDS)
    data = {d: {w['key']: km(w['key'], d) for w in WORLDS} for d in DEST}
    return '''<section class="sec dark2 commute" id="locations" data-commute aria-labelledby="com-h">
  <div class="wrap cgrid">
    <div class="cmap"><svg viewBox="0 0 %d %d" role="img" aria-labelledby="cmt"><title id="cmt">Map of west Hyderabad with the three projects and the road routes to major workplaces and landmarks.</title>
      <g class="faint">%s</g><g class="live">%s</g>%s%s</svg></div>
    <div class="cside">
      <span class="eyebrow" data-r>Your day, mapped</span>
      <h2 class="h2" id="com-h" style="margin:22px 0 20px" data-r data-d="1">Home is a place. <span class="gold it">It is also a distance.</span></h2>
      <p class="lead" data-r data-d="2">Pick the place you go to most and follow the road home.</p>
      <div class="chips" role="group" aria-label="Destination" data-r data-d="2">%s</div>
      <ul class="crow" aria-live="polite" data-r data-d="3">%s</ul>
      <p class="note">Approximate road distance. Routes © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>.</p>
      <script type="application/json" id="com-data">%s</script>
    </div>
  </div>
</section>''' % (MW, MH, faint, live, dests, pins, chips, rows, _json(data))


# ---------- Floor-plan explorer ----------
def explorer(uid, groups, project, group_label, item_label):
    """groups: [{label, items:[{label, sub, title, rows:[[k,v]], views:[{label,src}]}]}]"""
    g0 = groups[0]; it = g0['items'][0]; v0 = it['views'][0]
    gb = ''.join('<button type="button" aria-pressed="%s">%s</button>' % ('true' if i == 0 else 'false', g['label']) for i, g in enumerate(groups))
    ib = ''.join('<button type="button" aria-pressed="%s"><b>%s</b><small>%s</small></button>' % ('true' if i == 0 else 'false', x['label'], x['sub']) for i, x in enumerate(g0['items']))
    vb = ''.join('<button type="button" aria-pressed="%s">%s</button>' % ('true' if i == 0 else 'false', v['label']) for i, v in enumerate(it['views']))
    rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % tuple(r) for r in it['rows'])
    return '''<div class="xp" data-xp data-project="%s">
  <div class="xpick"><div class="xg" role="group" aria-label="%s">%s</div><div class="xi" role="group" aria-label="%s">%s</div></div>
  <div class="xmain">
    <div class="xview" data-gallery><div class="xv" role="group" aria-label="Floor"%s>%s</div>
      <a class="ximg" href="%s" data-lb data-cap="%s"><img src="%s" alt="%s floor plan" loading="lazy" decoding="async"></a>
      <p class="note">Tap the plan to enlarge.</p></div>
    <div class="xside"><span class="eyebrow xsub">%s</span><h3 class="h3 xt" aria-live="polite">%s</h3><table>%s</table>
      <a class="btn sm xask" href="%s" target="_blank" rel="noopener">Is this one available? <span class="arr">→</span></a></div>
  </div>
  <script type="application/json">%s</script>
</div>''' % (escape(project), group_label, gb, item_label, ib, ' hidden' if len(it['views']) < 2 else '', vb, v0['src'], escape(it['title']), v0['src'], escape(it['title']),
             it.get('eb', it['sub']), it['title'], rows, wa('Hello Sithara Properties, is the %s home at %s available? Please share the price.' % (it['title'], project)), _json(groups))


# ---------- Day / dusk slider ----------
def daydusk(day, dusk, alt):
    return '''<div class="dd" data-dd style="--p:50%%">
  <div class="dday">%s</div><div class="ddusk">%s</div>
  <span class="ddl l">Morning</span><span class="ddl r">Evening</span><div class="ddh" aria-hidden="true">%s</div>
  <input type="range" min="0" max="100" value="50" aria-label="Slide between morning and evening">
</div>''' % (img(day, alt + ' by day', '100vw'), img(dusk, alt + ' at dusk', '100vw'), STAR)


# ---------- Chapter navigation, endings ----------
def chapters(name, items, preset):
    return '''<nav class="chap" aria-label="On this page" data-chap><div class="wrap"><b>%s</b><div class="cl">%s</div></div></nav>''' % (
        name, ''.join('<a href="#%s">%s</a>' % x for x in items))


def abar(name):
    return '''<div class="abar" aria-label="Quick actions"><a href="tel:+%s">%s<span>Call</span></a><a href="%s" target="_blank" rel="noopener">%s<span>WhatsApp</span></a><a class="p" href="#enquire">Book a visit</a></div>''' % (
        PHONE, icon('phone'), wa('Hello Sithara Properties, I am looking at %s.' % name), icon('wa'))


def recap(title, items):
    """The three things worth remembering, just before the enquiry form."""
    return '''<section class="sec recap"><div class="wrap">
  <div class="head center"><span class="eyebrow c" data-r>If you remember three things</span><h2 class="h2" data-r data-d="1">%s</h2></div>
  <ol>%s</ol></div></section>''' % (title, ''.join('<li data-r data-d="%d"><b class="gold">%s</b><span>%s</span></li>' % (i + 1, a, b) for i, (a, b) in enumerate(items)))


def next_up(key):
    w = BY[key]
    return '''<a class="nextup" href="%s" data-vtlink><div class="nbg" data-vt>%s</div><div class="wrap"><span class="eyebrow">Next</span><span class="nw">The %s</span><span class="nn">%s, %s <i>→</i></span></div></a>''' % (
        w['file'], img(w['img'], '', '100vw'), w['word'], w['name'], w['place'])
