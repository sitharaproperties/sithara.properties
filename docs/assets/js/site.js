/* Sithara Properties — small, dependency-free site script (deferred). */
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement;
  var PHONE = '917702400616';
  var reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function wa(text) { return 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text); }

  /* Header state + WhatsApp button */
  var hdr = d.querySelector('.hdr'), fab = d.querySelector('.wa-fab'), ticking = false;
  function onScroll() {
    var y = w.scrollY;
    if (hdr) hdr.classList.toggle('scrolled', y > 40);
    if (fab) fab.classList.toggle('on', y > 500);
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

  /* Footer year */
  d.querySelectorAll('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });
  root.classList.add('ready');
})();
