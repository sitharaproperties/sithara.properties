/* Sithara Properties — small, dependency-free site script (deferred). */
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement;
  var PHONE = '917702400616';
  var reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function wa(text) { return 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text); }

  /* Header state + WhatsApp button */
  var hdr = d.querySelector('.hdr'), fab = d.querySelector('.wa-fab'), abar = d.querySelector('.abar'), hooks = [], ticking = false;
  function onScroll() {
    var y = w.scrollY;
    if (hdr) hdr.classList.toggle('scrolled', y > 40);
    if (fab) fab.classList.toggle('on', y > 500);
    if (abar) abar.classList.toggle('on', y > 420);
    var max = root.scrollHeight - w.innerHeight;
    root.style.setProperty('--sp', max > 0 ? Math.min(y / max, 1).toFixed(4) : 0);
    hooks.forEach(function (h) { h(y); });
    ticking = false;
  }
  w.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* Mobile menu */
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = d.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });
  d.querySelectorAll('.mnav a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); }); });

  /* Intro animations on first paint */
  requestAnimationFrame(function () { requestAnimationFrame(function () { d.body.classList.add('loaded'); }); });

  /* SVG line drawing: measure stroke lengths */
  d.querySelectorAll('.draw').forEach(function (g) {
    g.querySelectorAll('path,line,rect,polyline,circle').forEach(function (el) {
      try { el.style.setProperty('--len', Math.ceil(el.getTotalLength()) + 1); } catch (e) {}
    });
  });

  /* Count-up numbers */
  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count')), dec = (el.getAttribute('data-count').split('.')[1] || '').length;
    var fmt = function (v) { return v.toLocaleString('en-IN', { minimumFractionDigits: dec, maximumFractionDigits: dec }); };
    if (reduce) { el.textContent = fmt(end); return; }
    var t0 = null, dur = 1800;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(end * e);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  /* Scroll reveals */
  var targets = d.querySelectorAll('[data-r],.reveal-img,.lines:not(.now),.draw,[data-count],.art');
  if ('IntersectionObserver' in w && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        el.classList.add('in');
        if (el.hasAttribute('data-count')) countUp(el);
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('in'); if (el.hasAttribute('data-count')) countUp(el); });
  }

  /* Tabs */
  d.querySelectorAll('[role="tablist"]').forEach(function (list) {
    var tabs = list.querySelectorAll('[role="tab"]');
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', on);
          d.getElementById(t.getAttribute('aria-controls')).hidden = !on;
        });
      });
    });
  });

  /* Lightbox: any [data-lb] link inside a [data-gallery] group */
  var lb, lbImg, lbCap, group = [], idx = 0;
  function show(i) {
    idx = (i + group.length) % group.length;
    var a = group[idx];
    lbImg.src = a.getAttribute('href');
    lbImg.alt = a.getAttribute('data-cap') || '';
    lbCap.textContent = (a.getAttribute('data-cap') || '') + '  ·  ' + (idx + 1) + ' / ' + group.length;
  }
  function close() { lb.classList.remove('open'); d.body.style.overflow = ''; }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-lb]');
    if (!a) return;
    e.preventDefault();
    if (!lb) {
      lb = d.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Image viewer');
      lb.innerHTML = '<img alt=""><button class="x" aria-label="Close">&#x2715;</button><button class="pv" aria-label="Previous">&#8592;</button><button class="nx" aria-label="Next">&#8594;</button><div class="lbcap"></div>';
      d.body.appendChild(lb); lbImg = lb.querySelector('img'); lbCap = lb.querySelector('.lbcap');
      lb.querySelector('.x').onclick = close;
      lb.querySelector('.pv').onclick = function () { show(idx - 1); };
      lb.querySelector('.nx').onclick = function () { show(idx + 1); };
      lb.addEventListener('click', function (ev) { if (ev.target === lb) close(); });
      d.addEventListener('keydown', function (ev) {
        if (!lb.classList.contains('open')) return;
        if (ev.key === 'Escape') close(); else if (ev.key === 'ArrowLeft') show(idx - 1); else if (ev.key === 'ArrowRight') show(idx + 1);
      });
    }
    var scope = a.closest('[data-gallery]') || d;
    group = Array.prototype.slice.call(scope.querySelectorAll('[data-lb]'));
    show(group.indexOf(a));
    lb.classList.add('open'); d.body.style.overflow = 'hidden';
    lb.querySelector('.x').focus();
  });

  /* Enquiry forms -> WhatsApp */
  d.querySelectorAll('form.form').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var box = f.querySelector('.msg'), name = f.name.value.trim(), phone = f.phone.value.trim();
      var digits = phone.replace(/\D/g, '');
      box.className = 'msg';
      if (!name) { box.className = 'msg err'; box.textContent = 'Please enter your name.'; f.name.focus(); return; }
      if (digits.length < 10 || digits.length > 13) { box.className = 'msg err'; box.textContent = 'Please enter a valid phone number.'; f.phone.focus(); return; }
      var lines = ['Hello Sithara Properties, I would like to enquire.', 'Name: ' + name, 'Phone: ' + phone];
      if (f.project) lines.push('Project: ' + (f.project.value || 'Not sure yet'));
      if (f.date && f.date.value) lines.push('Preferred visit date: ' + f.date.value);
      if (f.message && f.message.value.trim()) lines.push('Message: ' + f.message.value.trim());
      box.className = 'msg ok'; box.textContent = 'Opening WhatsApp with your details. Just press send.';
      w.open(wa(lines.join('\n')), '_blank', 'noopener');
    });
  });

  /* ---------- Experience layer ---------- */
  function each(sel, fn, ctx) { Array.prototype.forEach.call((ctx || d).querySelectorAll(sel), fn); }
  function press(btns, on) { btns.forEach(function (b) { b.setAttribute('aria-pressed', b === on); }); }
  function esc(t) { var n = d.createElement('i'); n.textContent = t; return n.innerHTML; }
  function json(node) { return JSON.parse(node.textContent); }
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  /* Remember the last project on this device, for the welcome-back link */
  var proj = d.body.getAttribute('data-project');
  if (proj) store.set('sp-last', { name: proj, file: location.pathname.split('/').pop() });

  /* Shared-image page transition: the tapped picture becomes the next hero */
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-vtlink]');
    if (!a) return;
    var box = a.matches('.nextup') ? a : a.closest('.wcard'), im = box && box.querySelector('[data-vt]');
    each('.hero.sub>.bg', function (b) { b.style.viewTransitionName = 'none'; });
    if (im) im.style.viewTransitionName = 'phero';
  });
  w.addEventListener('pageshow', function (e) { if (e.persisted) each('[data-vt],.hero.sub>.bg', function (n) { n.style.viewTransitionName = ''; }); });

  /* Home hero: three worlds */
  each('[data-worlds]', function (hero) {
    var layers = hero.querySelectorAll('.wl'), words = hero.querySelectorAll('.ww'), doors = Array.prototype.slice.call(hero.querySelectorAll('.door'));
    var go = hero.querySelector('.wgo'), gn = hero.querySelector('.wgn'), seam = hero.querySelector('.seam'), cur = 0, timer = 0, stopped = reduce, visible = true, ready = false, held = !!d.querySelector('.veil');
    function hydrate() {
      if (ready) return; ready = true;
      each('[data-srcset]', function (n) { n.srcset = n.getAttribute('data-srcset'); n.removeAttribute('data-srcset'); }, hero);
      each('[data-src]', function (n) { n.src = n.getAttribute('data-src'); n.removeAttribute('data-src'); }, hero);
    }
    function set(i) {
      if (i === cur) return;
      hydrate();
      Array.prototype.forEach.call(layers, function (l, n) {
        l.classList.toggle('was', n === cur);
        l.classList.remove('go');
        l.classList.toggle('on', n === i);
      });
      void hero.offsetWidth;
      if (!reduce) { layers[i].classList.add('go'); seam.classList.remove('go'); void seam.offsetWidth; seam.classList.add('go'); }
      Array.prototype.forEach.call(words, function (x, n) { x.classList.toggle('on', n === i); });
      doors.forEach(function (x, n) { x.classList.toggle('on', n === i); });
      press(doors, doors[i]);
      go.href = doors[i].getAttribute('data-href'); gn.textContent = doors[i].getAttribute('data-name');
      cur = i;
    }
    function play() {
      clearTimeout(timer);
      hero.classList.toggle('playing', !stopped && !held);
      if (stopped || held || !visible || d.hidden) return;
      timer = setTimeout(function next() {
        var i = (cur + 1) % layers.length, im = layers[i].querySelector('img');
        hydrate();
        if (im && !(im.complete && im.naturalWidth)) { timer = setTimeout(next, 300); return; }
        set(i); play();
      }, 4000);
    }
    function stop() { stopped = true; clearTimeout(timer); hero.classList.remove('playing'); }
    doors.forEach(function (b, i) { b.addEventListener('click', function () { stop(); set(i); }); });
    var x0 = null;
    hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    hero.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 60) { stop(); set((cur + (dx < 0 ? 1 : layers.length - 1)) % layers.length); }
    }, { passive: true });
    if ('IntersectionObserver' in w) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; play(); }, { threshold: .3 }).observe(hero);
    d.addEventListener('visibilitychange', play);
    if (d.readyState === 'complete') hydrate(); else w.addEventListener('load', function () { setTimeout(hydrate, 300); });
    if (held) setTimeout(function () { held = false; play(); }, 1100); else play();
    var last = store.get('sp-last'), pill = hero.querySelector('.resume');
    if (last && last.name && /^[\w-]+\.html$/.test(last.file || '')) { pill.href = last.file; pill.querySelector('b').textContent = 'Continue with ' + last.name; pill.hidden = false; }
  });

  /* Sentence that lights up word by word as it is read */
  each('[data-light]', function (p) {
    p.innerHTML = p.innerHTML.replace(/(<[^>]+>)|([^\s<]+)/g, function (m, tag, word) { return tag || '<span class="wd">' + word + '</span>'; });
    var ws = p.querySelectorAll('.wd');
    function upd() {
      var r = p.getBoundingClientRect(), t = (w.innerHeight * .88 - r.top) / (w.innerHeight * .5);
      for (var i = 0; i < ws.length; i++) ws[i].classList.toggle('lit', reduce || i / ws.length < t);
    }
    hooks.push(upd); upd();
  });

  /* Home finder */
  each('[data-finder]', function (f) {
    var P = json(d.getElementById('find-data')), qs = f.querySelectorAll('.fq'), res = f.querySelector('.fres'), ans = {}, step = 0;
    function show(i) {
      step = i; f.setAttribute('data-step', i);
      Array.prototype.forEach.call(qs, function (q, n) { q.hidden = n !== i; });
      res.hidden = i < 3;
      if (i === 3) result();
    }
    function result() {
      var s = { ameya: 0, iconia: 0, vessella: 0 };
      if (ans.home === 'villa') { s.ameya += 4; s.vessella += 4; } else if (ans.home === 'tower') s.iconia += 6; else { s.ameya += 1; s.iconia += 1; s.vessella += 1; }
      if (ans.work === 'it') { s.iconia += 2; s.vessella += 2; } else { s.ameya += 2; }
      if (ans.budget === 'low') { s.iconia += 5; s.ameya -= 1; s.vessella -= 6; } else if (ans.budget === 'mid') { s.ameya += 3; s.iconia += 2; s.vessella -= 3; } else { s.vessella += 4; s.ameya += 1; }
      var order = Object.keys(s).sort(function (a, b) { return s[b] - s[a]; }), k = order[0], o = order[1], p = P[k], why = [];
      if (k === 'ameya') {
        why.push('Your own triplex villa on 267 sq.yd. or more, with parking at the door.');
        why.push(ans.work === 'west' ? 'It is in Patancheru, on your side of the city.' : ans.work === 'home' ? 'A 2,100 sq.yd. park and a 21,800 sq.ft. clubhouse for the days you never leave.' : 'HITEC City is about 28 km by road. The trade is a villa and a park for a longer drive.');
        why.push('Prices start at ₹2.09 Cr*, before facing premium, charges and taxes.');
      } else if (k === 'iconia') {
        why.push(ans.budget === 'low' && ans.home === 'villa' ? 'Our villas start above ₹2 Cr, so this is the closest fit to your budget.' : 'High floors in towers of up to 35 storeys, over 22 acres.');
        why.push(ans.work === 'it' ? 'Gachibowli is about 5 km away and HITEC City about 7 km.' : ans.work === 'west' ? 'Miyapur Metro is about 9 km by road.' : 'Two clubhouses, a cricket ground, a pool and a temple downstairs.');
        why.push(ans.budget === 'high' ? 'Tower Everest has 4 BHK homes from 3,225 to 3,550 sq.ft.' : '2 and 3 BHK homes from 1,360 sq.ft., with prices from ₹1.23 Cr*.');
      } else {
        why.push('A finished villa with its own garden. Walk through it before you decide.');
        why.push(ans.work === 'it' ? 'Gachibowli is about 7 km away and HITEC City about 9 km.' : 'Tennis, squash, a pool and a spa inside the gate.');
        why.push('Nineteen layouts, from 3,243 to 4,467 sq.ft. Ask us for today\'s price.');
      }
      var labels = []; Array.prototype.forEach.call(f.querySelectorAll('.sel'), function (b) { labels.push(b.textContent); });
      var link = wa('Hello Sithara Properties, your home finder suggested ' + p.name + '.\nI am looking for: ' + labels.join('; ') + '.\nPlease share availability and price.');
      var star = f.querySelector('.fprog .star').outerHTML;
      res.innerHTML = '<div class="fi"><img src="' + p.img + '" alt=""></div><div class="ft"><p class="fw">You belong in the ' + p.word + '</p><h3>' + esc(p.name) + '</h3><p class="muted" style="margin:0">' + esc(p.place) + ' · ' + esc(p.price) + '</p><ul>' +
        why.map(function (x) { return '<li>' + star + '<span>' + esc(x) + '</span></li>'; }).join('') + '</ul><div class="btns"><a class="btn sm" href="' + p.file + '">See the home <span class="arr">→</span></a><a class="btn ghost sm" target="_blank" rel="noopener" href="' + link + '">Send to Razak</a></div>' +
        '<p class="alt">Close second: <a href="' + P[o].file + '">' + esc(P[o].name) + '</a>. <button type="button">Start again</button></p></div>';
      res.querySelector('.alt button').onclick = function () { ans = {}; each('.sel', function (b) { b.classList.remove('sel'); }, f); show(0); qs[0].querySelector('button').focus(); };
      each('select[name=project]', function (sel) { sel.value = p.name; });
      res.focus({ preventScroll: true });
    }
    Array.prototype.forEach.call(qs, function (q, i) {
      if (i) { var b = d.createElement('button'); b.type = 'button'; b.className = 'fback'; b.textContent = 'Back'; b.onclick = function () { show(i - 1); }; q.appendChild(b); }
      each('.fopts button', function (b) {
        b.addEventListener('click', function () {
          each('.sel', function (x) { x.classList.remove('sel'); }, q); b.classList.add('sel');
          ans[q.getAttribute('data-q')] = b.getAttribute('data-v');
          setTimeout(function () { show(i + 1); if (i < 2) qs[i + 1].querySelector('button').focus({ preventScroll: true }); }, reduce ? 0 : 260);
        });
      }, q);
    });
  });

  /* Commute map */
  each('[data-commute]', function (c) {
    var J = json(d.getElementById('com-data')), D = J.km, F = J.frames, chips = Array.prototype.slice.call(c.querySelectorAll('.chips button'));
    var svg = c.querySelector('.cmap svg'), geo = svg.querySelector('.geo'), zoom = c.querySelector('.czoom'), at = F.west, raf = 0, wait = 0, dest = 'hitec', whole = false;
    var pts = Array.prototype.map.call(svg.querySelectorAll('[data-x]'), function (n) { return [n, +n.getAttribute('data-x'), +n.getAttribute('data-y')]; });
    function put(f) {
      at = f;
      svg.style.setProperty('--z', f[0]);
      geo.setAttribute('transform', 'translate(' + f[1] + ' ' + f[2] + ') scale(' + f[0] + ')');
      pts.forEach(function (p) { p[0].setAttribute('transform', 'translate(' + (p[1] * f[0] + f[1]).toFixed(1) + ' ' + (p[2] * f[0] + f[2]).toFixed(1) + ')'); });
    }
    /* Glide between frames around the one point that stays still, as a camera would */
    function fly(name, ms) {
      var a = at, b = F[name], t0 = 0, k = a[0] - b[0];
      cancelAnimationFrame(raf); svg.setAttribute('data-at', name);
      if (reduce || Math.abs(k) < 1e-4) { svg.classList.remove('mv'); put(b); return; }
      var px = (b[1] - a[1]) / k, py = (b[2] - a[2]) / k;
      svg.classList.add('mv');
      raf = requestAnimationFrame(function step(t) {
        t0 = t0 || t;
        var q = Math.min((t - t0) / ms, 1), e = q < .5 ? 4 * q * q * q : 1 - Math.pow(2 - 2 * q, 3) / 2, z = a[0] * Math.pow(b[0] / a[0], e);
        if (q < 1) { put([z, a[1] + px * (a[0] - z), a[2] + py * (a[0] - z)]); raf = requestAnimationFrame(step); } else { put(b); svg.classList.remove('mv'); }
      });
    }
    function home() { return dest === 'air' ? 'air' : 'west'; }
    function light() {
      each('.rt,.dst', function (r) { r.classList.toggle('on', r.getAttribute('data-d') === dest); }, c);
      var v = D[dest], max = Math.max(v.ameya, v.iconia, v.vessella);
      each('.crow li', function (li) { var n = v[li.getAttribute('data-o')]; li.querySelector('span b').textContent = n; li.style.setProperty('--w', (n / max * 100) + '%'); }, c);
      each('[data-km]', function (t) { t.textContent = v[t.getAttribute('data-km')] + ' km'; }, c);
    }
    function set(k) { clearTimeout(wait); svg.classList.remove('intro'); dest = k; whole = false; zoom.setAttribute('aria-pressed', 'false'); light(); fly(home(), 1500); }
    chips.forEach(function (b) { b.addEventListener('click', function () { press(chips, b); set(b.getAttribute('data-d')); }); });
    zoom.addEventListener('click', function () { clearTimeout(wait); svg.classList.remove('intro'); whole = !whole; zoom.setAttribute('aria-pressed', String(whole)); light(); fly(whole ? 'city' : home(), 1500); });
    if (reduce || !('IntersectionObserver' in w)) { light(); return; }
    /* First sight: the ring road draws the city, then the map settles on the west */
    each('.rt,.dst', function (r) { r.classList.remove('on'); }, c);
    svg.setAttribute('data-at', 'city'); put(F.city);
    var o = new IntersectionObserver(function (e) {
      if (!e[0].isIntersecting) return; o.disconnect();
      if (svg.getAttribute('data-at') !== 'city' || whole) return;
      svg.classList.add('intro');
      wait = setTimeout(function () { svg.classList.remove('intro'); fly('west', 2200); wait = setTimeout(light, 1500); }, 2300);
    }, { threshold: .3 }); o.observe(c.querySelector('.cmap'));
  });

  /* Floor-plan explorer */
  each('[data-xp]', function (x) {
    var G = json(x.querySelector('script')), g = 0, i = 0, v = 0, name = x.getAttribute('data-project');
    var xi = x.querySelector('.xi'), xv = x.querySelector('.xv'), a = x.querySelector('.ximg'), im = a.querySelector('img'), gb = Array.prototype.slice.call(x.querySelectorAll('.xg button'));
    function items() {
      xi.innerHTML = G[g].items.map(function (t, n) { return '<button type="button" aria-pressed="' + (n === i) + '"><b>' + esc(t.label) + '</b><small>' + esc(t.sub) + '</small></button>'; }).join('');
      xi.scrollLeft = 0;
    }
    function draw() {
      var t = G[g].items[i], n = t.views[v] || t.views[v = 0];
      xv.hidden = t.views.length < 2;
      xv.innerHTML = t.views.map(function (y, k) { return '<button type="button" aria-pressed="' + (k === v) + '">' + esc(y.label) + '</button>'; }).join('');
      a.classList.add('sw');
      var pre = new Image(); pre.onload = pre.onerror = function () { if (pre.want !== a.getAttribute('href')) return; im.src = pre.want; im.alt = t.title + ', ' + n.label + ' floor plan'; a.classList.remove('sw'); };
      pre.want = n.src; a.href = n.src; a.setAttribute('data-cap', t.title + (t.views.length > 1 ? ', ' + n.label : '')); pre.src = n.src;
      x.querySelector('.xsub').textContent = t.eb || t.sub; x.querySelector('.xt').textContent = t.title;
      x.querySelector('table').innerHTML = t.rows.map(function (r) { return '<tr><td>' + esc(r[0]) + '</td><td>' + esc(r[1]) + '</td></tr>'; }).join('');
      x.querySelector('.xask').href = wa('Hello Sithara Properties, is the ' + t.title + ' home at ' + name + ' available? Please share the price.');
    }
    gb.forEach(function (b, n) { b.addEventListener('click', function () { g = n; i = 0; press(gb, b); items(); draw(); }); });
    xi.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var bs = Array.prototype.slice.call(xi.children); i = bs.indexOf(b); press(bs, b); draw(); });
    xv.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; v = Array.prototype.indexOf.call(xv.children, b); draw(); xv.children[v].focus(); });
  });

  /* Day / dusk: opens at the light it is in Hyderabad right now, then follows your finger */
  each('[data-dd]', function (b) {
    var r = b.querySelector('input'), h = (new Date().getUTCHours() + 5.5) % 24, home = h >= 6.5 && h < 17.5 ? 72 : 28;
    function set(p) { b.style.setProperty('--p', p + '%'); }
    r.addEventListener('input', function () { r.touched = true; set(r.value); });
    if (reduce || !('IntersectionObserver' in w)) { r.value = home; set(home); return; }
    var o = new IntersectionObserver(function (e) {
      if (!e[0].isIntersecting) return; o.disconnect();
      var t0 = 0; (function step(t) { if (r.touched) return; t0 = t0 || t; var q = Math.min((t - t0) / 2200, 1), z = q * q * (3 - 2 * q); var p = 96 + (home - 96) * z; set(p); if (q < 1) requestAnimationFrame(step); else r.value = home; })(performance.now());
    }, { threshold: .45 }); o.observe(b);
  });

  /* Chapter navigation */
  each('[data-chap]', function (n) {
    var links = Array.prototype.slice.call(n.querySelectorAll('.cl a')), secs = links.map(function (a) { return d.getElementById(a.getAttribute('href').slice(1)); }), box = n.querySelector('.cl'), was = -1;
    hooks.push(function () {
      var on = -1; secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < w.innerHeight * .4) on = i; });
      if (on === was) return; was = on; if (on < 0) box.scrollLeft = 0;
      links.forEach(function (a, i) { a.classList.toggle('on', i === on); if (i === on) { a.setAttribute('aria-current', 'true'); box.scrollTo({ left: a.offsetLeft - box.clientWidth / 2 + a.offsetWidth / 2, behavior: 'smooth' }); } else a.removeAttribute('aria-current'); });
    });
  });
  onScroll();

  /* Footer year */
  d.querySelectorAll('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });
  root.classList.add('ready');
})();
