"""Interactive pieces shared by the pages: project identities, home hero, home finder,
commute map, floor-plan explorer, day/dusk slider, chapter navigation and page endings."""
import json, math, os, re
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
    <h1 class="wh"><span class="sr">Villas and apartments in west Hyderabad: live in the garden, the skyline or the woods.</span><span aria-hidden="true"><span class="w1 fade-up">Live in the</span><span class="wword">%s</span></span></h1>
    <p class="lead fade-up d2">Villas and apartments for sale in Kondapur and Patancheru, and one advisor who knows every plan, facing and price by heart.</p>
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
    <div class="wmid"><h3><a href="%s"><small>The %s</small> %s</a></h3>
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


# ---------- Commute map (true positions, real roads) ----------
# tools/data/city.json holds the outline of Hyderabad and routes.json the drives, both on one
# grid: 1 unit = 10 m from 78.10 E, 17.72 N. A frame is the part of that grid the map shows.
MW, MH = 640, 842


def _xy(la, lo):
    return round((lo - 78.10) * math.cos(math.radians(17.45)) * 11132), round((17.72 - la) * 11065)


def _frame(cx, cy, width):
    z = MW / width
    return [round(z, 4), round(MW / 2 - cx * z, 1), round(MH / 2 - cy * z, 1)]


FRAMES = {'west': _frame(2400, 2440, 2120), 'city': _frame(3790, 3500, 5650), 'air': _frame(2830, 3480, 3900)}
DEST = ['hitec', 'gachi', 'fin', 'micro', 'inorbit', 'amb', 'metro', 'air']

# (x, y, angle, anchor, offset x, offset y, frames it shows in, style, words)
LABELS = [
    (1570, 2713, 81, 'middle', 0, 19, 'west air', 'road', 'Outer Ring Road'),
    (5330, 5245, -32, 'middle', 0, 20, 'city', 'road', 'Outer Ring Road'),
    (2075, 2310, 25, 'middle', 0, -13, 'west', 'road', 'Mumbai Highway, NH 65'),
    (2770, 3200, 41, 'middle', 0, 20, 'west', 'road', 'Old Mumbai Highway'),
    (1040, 1815, 0, 'start', 0, 34, 'city', 'way', 'to Mumbai'),
    (4090, 760, 0, 'start', 12, 0, 'city', 'way', 'to Nagpur'),
    (6560, 2890, 0, 'end', 0, -14, 'city', 'way', 'to Warangal'),
    (6560, 4570, 0, 'end', 0, 24, 'city', 'way', 'to Vijayawada'),
    (3975, 6120, 0, 'start', 12, 0, 'city', 'way', 'to Srisailam'),
    (2170, 5939, 0, 'end', -10, 0, 'city air', 'way', 'to Bengaluru'),
    (2110, 3790, 0, 'middle', 0, 0, 'west city air', 'lake', 'Osman Sagar'),
    (2690, 4560, 0, 'middle', 0, 0, 'city air', 'lake', 'Himayat Sagar'),
    (3965, 3290, 0, 'start', 16, 4, 'city air', 'lake', 'Hussain Sagar'),
    (1770, 2117, 0, 'end', -14, 22, 'west', 'area', 'Patancheru'),
    (2790, 2470, 0, 'middle', 0, -12, 'west', 'area', 'Miyapur'),
    (3215, 2515, 0, 'start', 12, -6, 'west', 'area', 'Kukatpally'),
    (3300, 3185, 0, 'middle', 0, 0, 'west', 'area', 'Jubilee Hills'),
    (2360, 3515, 0, 'middle', 0, 14, 'west', 'area', 'Kokapet'),
    (3979, 3966, 0, 'start', 10, 5, 'city air', 'area', 'Charminar'),
    (4265, 3150, 0, 'start', 8, -6, 'city', 'area', 'Secunderabad'),
]


def _end(path):
    n = [int(v) for v in re.findall(r'-?\d+', path)]
    return sum(n[0::2]), sum(n[1::2])


def _at(x, y, f):
    return 'translate(%s %s)' % (round(x * f[0] + f[1], 1), round(y * f[0] + f[2], 1))


def commute():
    R, C = load('routes.json'), load('city.json')
    west = FRAMES['west']
    live = ''.join('<path class="rt%s" data-d="%s" pathLength="1" d="%s"/>' % (' on' if d == 'hitec' else '', d, R['routes'][w['key'] + '|' + d]['d']) for d in DEST for w in WORLDS)
    names = ''.join('<g data-x="%s" data-y="%s" transform="%s" class="mlb %s" data-in="%s"><text%s x="%s" y="%s" text-anchor="%s">%s</text></g>' % (
        x, y, _at(x, y, west), kind, frames, ' transform="rotate(%s)"' % ang if ang else '', dx, dy, an, words) for x, y, ang, an, dx, dy, frames, kind, words in LABELS)
    off = {'hitec': (13, -8, 'start'), 'inorbit': (13, 17, 'start'), 'amb': (13, -6, 'start'), 'metro': (13, 18, 'start'), 'gachi': (13, 5, 'start'), 'micro': (-13, 6, 'end'), 'fin': (13, 6, 'start'), 'air': (14, 0, 'start')}
    dests = pins = ''
    for d in DEST:
        n = R['dest'][d][0]; x, y = _end(R['routes']['iconia|' + d]['d']); dx, dy, an = off[d]
        dests += '<g data-x="%s" data-y="%s" transform="%s" class="dst%s" data-d="%s"><circle r="4"/><text x="%s" y="%s" text-anchor="%s">%s</text></g>' % (x, y, _at(x, y, west), ' on' if d == 'hitec' else '', d, dx, dy, an, n)
    side = {'ameya': (18, -6, 'start'), 'iconia': (-18, 8, 'end'), 'vessella': (-18, -6, 'end')}
    for w in WORLDS:
        x, y = _xy(*R['origins'][w['key']]); dx, dy, an = side[w['key']]
        pins += '<a href="%s" class="mst" data-x="%s" data-y="%s" transform="%s"><circle class="pulse" r="10"/><path d="M0-13c1 7.8 5.2 12 13 13-7.8 1-12 5.2-13 13-1-7.8-5.2-12-13-13C-5.2-1-1-5.2 0-13z"/><text class="pl" x="%s" y="%s" text-anchor="%s">The %s</text><text class="ps" x="%s" y="%s" text-anchor="%s">%s, <tspan data-km="%s">%d km</tspan></text></a>' % (
            w['file'], x, y, _at(x, y, west), dx, dy, an, w['word'], dx, dy + 18, an, w['name'], w['key'], km(w['key'], 'hitec'))
    chips = ''.join('<button type="button" data-d="%s" aria-pressed="%s">%s</button>' % (d, 'true' if d == 'hitec' else 'false', R['dest'][d][0]) for d in DEST)
    rows = ''.join('<li data-o="%s"><a href="%s"><b>The %s</b><small>%s</small></a><i><s></s></i><span><b>%d</b> km</span></li>' % (w['key'], w['file'], w['word'], w['name'], km(w['key'], 'hitec')) for w in WORLDS)
    far = ''.join('<radialGradient id="far-%s" gradientUnits="userSpaceOnUse" cx="3800" cy="3480" r="4200"><stop offset=".6" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>' % (k, c, c) for k, c in (('g', '#c9a45c'), ('w', '#8fb3bd')))
    data = {'km': {d: {w['key']: km(w['key'], d) for w in WORLDS} for d in DEST}, 'frames': FRAMES}
    return '''<section class="sec dark2 commute" id="locations" data-commute aria-labelledby="com-h">
  <div class="wrap cgrid">
    <div class="cmap"><svg viewBox="0 0 %d %d" data-at="west" style="--z:%s" role="group" aria-labelledby="cmt"><title id="cmt">Map of Hyderabad: the Outer Ring Road, the highways, metro lines and lakes, with the three projects in the west and the drive from each to the place you pick.</title>
      <defs>%s</defs>
      <g class="geo" transform="translate(%s %s) scale(%s)" stroke="#c9a45c" aria-hidden="true"><path class="ring" pathLength="1" d="%s"/><g stroke="url(#far-w)"><path class="riv" d="%s"/></g><path class="lake" stroke="#8fb3bd" d="%s"/><g stroke="url(#far-g)"><path class="st" d="%s"/><path class="rd" d="%s"/><path class="hw" d="%s"/></g><g stroke="#efe6d2"><path class="mt" d="%s"/><path class="rw" d="%s"/></g><g stroke="#ecd39a">%s</g></g>
      <g aria-hidden="true">%s%s</g>%s</svg>
      <button type="button" class="czoom" aria-pressed="false">Whole city</button></div>
    <div class="chead">
      <span class="eyebrow" data-r>Your day, mapped</span>
      <h2 class="h2" id="com-h" style="margin:22px 0 20px" data-r data-d="1">Home is a place. <span class="gold it">It is also a distance.</span></h2>
      <p class="lead" data-r data-d="2">Pick the place you go to most and follow the road home.</p>
      <div class="chips" role="group" aria-label="Destination" data-r data-d="2">%s</div>
    </div>
    <div class="cside">
      <ul class="crow" aria-live="polite" data-r data-d="3">%s</ul>
      <p class="note">Approximate road distance. Map and routes © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>.</p>
      <script type="application/json" id="com-data">%s</script>
    </div>
  </div>
</section>''' % (MW, MH, west[0], far, west[1], west[2], west[0], C['ring'], C['river'], C['lakes'], C['streets'], C['roads'], C['highways'], C['metro'], C['runway'], live, names, dests, pins, chips, rows, _json(data))


def km(o, d):
    return round(load('routes.json')['routes'][o + '|' + d]['km'])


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
