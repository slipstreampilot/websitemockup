/* ============================================================
   Greg Allen — Personal site mockup
   Shared interactivity
   ============================================================ */
(function () {
  'use strict';

  /* Mobile nav toggle
     -------------------------------------------------------- */
  function initMobileNav() {
    const toggle = document.querySelector('.mobile-toggle');
    const nav = document.querySelector('.site-nav');
    if (!toggle || !nav) return;
    toggle.addEventListener('click', function () {
      const isOpen = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
  }

  /* Header shadow on scroll
     -------------------------------------------------------- */
  function initHeaderScroll() {
    const header = document.querySelector('.site-header');
    if (!header) return;
    const update = function () {
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
  }

  /* Mark active nav item based on path
     -------------------------------------------------------- */
  function initActiveNav() {
    const path = window.location.pathname;
    document.querySelectorAll('.site-nav a').forEach(function (a) {
      const href = a.getAttribute('href') || '';
      const cleanHref = href.replace(/index\.html$/, '').replace(/\.html$/, '');
      const cleanPath = path.replace(/index\.html$/, '').replace(/\.html$/, '');
      if (cleanHref === '/' || cleanHref === '') return;
      if (cleanPath.startsWith(cleanHref)) a.classList.add('active');
    });
  }

  /* Render the home-page logo wall
     -------------------------------------------------------- */
  const OUTLET_STYLES = {
    'The New York Times':    '',                   // italic serif
    'Bloomberg':             'outlet-mark-bold',   // serif, non-italic
    'Financial Times':       '',
    'NPR':                   'outlet-mark-sans',
    'The Economist':         '',
    'The Washington Post':   '',
    'Wall Street Journal':   '',
    'Politico':              'outlet-mark-sans',
    'Reuters':               '',
    'CNN':                   'outlet-mark-sans',
    'Fox News':              'outlet-mark-sans',
    'BBC':                   'outlet-mark-sans',
    'CNBC':                  'outlet-mark-sans',
    'Fox Business':          'outlet-mark-sans',
    'TIME':                  'outlet-mark-sans',
    'WIRED':                 'outlet-mark-sans',
    'Foreign Affairs':       'outlet-mark-bold'
  };
  function renderLogoWall(target, outlets) {
    if (!target || !window.SITE_DATA) return;
    const list = outlets || window.SITE_DATA.topOutlets;
    target.innerHTML = list.map(function (outlet) {
      const cls = OUTLET_STYLES[outlet] || '';
      return '<span class="outlet-mark ' + cls + '">' + outlet + '</span>';
    }).join('');
  }

  /* Press page filterable list
     -------------------------------------------------------- */
  function initPressFilters() {
    const root = document.querySelector('[data-press-archive]');
    if (!root || !window.SITE_DATA) return;
    const listEl = root.querySelector('[data-press-list]');
    const countEl = root.querySelector('[data-press-count]');
    const yearChips = root.querySelectorAll('[data-year]');
    const searchInput = root.querySelector('[data-search]');
    const showMore = root.querySelector('[data-show-more]');

    let state = { year: 'all', search: '', shown: 30 };
    const allClips = window.SITE_DATA.pressClips.slice().sort(function (a, b) {
      return (b.date || '').localeCompare(a.date || '');
    });

    function getFiltered() {
      return allClips.filter(function (c) {
        if (state.year !== 'all' && (c.date || '').slice(0, 4) !== state.year) return false;
        if (state.search) {
          const s = state.search.toLowerCase();
          if (!(c.title || '').toLowerCase().includes(s) &&
              !(c.outlet || '').toLowerCase().includes(s)) return false;
        }
        return true;
      });
    }

    function render() {
      const filtered = getFiltered();
      const visible = filtered.slice(0, state.shown);
      countEl.textContent = filtered.length + ' mention' + (filtered.length === 1 ? '' : 's');
      listEl.innerHTML = visible.map(function (c) {
        const date = formatDate(c.date);
        const url = c.url ? c.url : '#';
        return '<a href="' + url + '" target="_blank" rel="noopener" class="archive-row">' +
               '<span class="archive-date">' + date + '</span>' +
               '<span class="archive-title">' + escapeHtml(c.title) + '</span>' +
               '<span class="archive-meta"><span>' + escapeHtml(c.outlet) + '</span></span>' +
               '</a>';
      }).join('');
      if (showMore) {
        showMore.style.display = (filtered.length > state.shown) ? 'inline-flex' : 'none';
        showMore.textContent = 'Show more (' + (filtered.length - state.shown) + ' remaining)';
      }
    }

    yearChips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        yearChips.forEach(function (c) { c.classList.remove('active'); });
        chip.classList.add('active');
        state.year = chip.dataset.year;
        state.shown = 30;
        render();
      });
    });
    if (searchInput) {
      let t;
      searchInput.addEventListener('input', function () {
        clearTimeout(t);
        t = setTimeout(function () {
          state.search = searchInput.value.trim();
          state.shown = 30;
          render();
        }, 180);
      });
    }
    if (showMore) {
      showMore.addEventListener('click', function () {
        state.shown += 30;
        render();
      });
    }

    render();
  }

  /* Writing archive filters
     -------------------------------------------------------- */
  function initWritingFilters() {
    const root = document.querySelector('[data-writing-archive]');
    if (!root || !window.SITE_DATA) return;
    const listEl = root.querySelector('[data-writing-list]');
    const countEl = root.querySelector('[data-writing-count]');
    const typeChips = root.querySelectorAll('[data-w-type]');
    const topicChips = root.querySelectorAll('[data-w-topic]');
    const searchInput = root.querySelector('[data-search]');

    // Pre-apply filter from URL query (?type=translation, ?topic=us-china)
    const params = new URLSearchParams(window.location.search);
    let state = {
      type:   params.get('type')  || 'all',
      topic:  params.get('topic') || 'all',
      search: ''
    };
    if (state.type !== 'all') {
      typeChips.forEach(function (c) {
        c.classList.toggle('active', c.dataset.wType === state.type);
      });
    }
    if (state.topic !== 'all') {
      topicChips.forEach(function (c) {
        c.classList.toggle('active', c.dataset.wTopic === state.topic);
      });
    }

    const items = (window.SITE_DATA.publications || window.SITE_DATA.writingItems || [])
      .slice()
      .sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); });

    function render() {
      const filtered = items.filter(function (item) {
        if (state.type !== 'all' && item.type !== state.type) return false;
        if (state.topic !== 'all' && (!item.topics || !item.topics.includes(state.topic))) return false;
        if (state.search) {
          const s = state.search.toLowerCase();
          if (!(item.title || '').toLowerCase().includes(s) &&
              !(item.publisher || '').toLowerCase().includes(s)) return false;
        }
        return true;
      });
      if (countEl) countEl.textContent = filtered.length + ' item' + (filtered.length === 1 ? '' : 's');
      listEl.innerHTML = filtered.map(renderWritingCard).join('') ||
        '<p class="muted" style="grid-column: 1 / -1; padding: 2rem;">No items match the current filters.</p>';
    }

    typeChips.forEach(function (c) {
      c.addEventListener('click', function () {
        typeChips.forEach(function (x) { x.classList.remove('active'); });
        c.classList.add('active');
        state.type = c.dataset.wType;
        render();
      });
    });
    topicChips.forEach(function (c) {
      c.addEventListener('click', function () {
        topicChips.forEach(function (x) { x.classList.remove('active'); });
        c.classList.add('active');
        state.topic = c.dataset.wTopic;
        render();
      });
    });
    if (searchInput) {
      let t;
      searchInput.addEventListener('input', function () {
        clearTimeout(t);
        t = setTimeout(function () {
          state.search = searchInput.value.trim();
          render();
        }, 180);
      });
    }

    render();
  }

  function renderWritingCard(item) {
    const href = item.url || '#';
    const venue = item.publisher || item.venue || '';
    const typeLabel = labelForType(item.type);
    const typeClass = 'card-type-' + (item.type || 'article').replace(/[^a-z]/g, '');
    return '<a href="' + href + '" class="card" target="_blank" rel="noopener">' +
           '<div class="card-type ' + typeClass + '">' + typeLabel + '</div>' +
           '<h3 class="card-title">' + escapeHtml(item.title) + '</h3>' +
           '<div class="card-meta">' +
           '<span>' + escapeHtml(venue) + '</span>' +
           '<span>' + formatDate(item.date) + '</span>' +
           '</div>' +
           '</a>';
  }

  function labelForType(t) {
    return ({
      'report':              'Report',
      'op-ed':               'Op-ed',
      'commentary':          'Commentary',
      'critical-questions':  'Critical questions',
      'testimony':           'Congressional Testimony',
      'translation':         'Translation',
      'article':             'Article',
      'podcast':             'Podcast',
      'event':               'Event'
    })[t] || 'Article';
  }

  /* Render topic tile counts on home page
     -------------------------------------------------------- */
  function renderTopicTilesCounts() {
    if (!window.SITE_DATA) return;
    const tiles = document.querySelectorAll('[data-topic-tile]');
    tiles.forEach(function (tile) {
      const slug = tile.dataset.topicTile;
      const count = window.SITE_DATA.writingItems.filter(function (i) {
        return i.topics && i.topics.includes(slug);
      }).length;
      const pressCount = window.SITE_DATA.pressClips.filter(function (c) {
        return c.topics && c.topics.includes(slug) && c.tier1;
      }).length;
      const countEl = tile.querySelector('.topic-tile-count');
      if (countEl) countEl.textContent = pressCount + ' press hits · ' + count + ' publication' + (count === 1 ? '' : 's');
    });
  }

  /* Render featured (recent) work cards on home page — newest signature pieces
     -------------------------------------------------------- */
  function renderRecentWork(target) {
    if (!target || !window.SITE_DATA) return;
    const sig = (window.SITE_DATA.publications || window.SITE_DATA.writingItems || [])
      .filter(function (i) { return i.signature; })
      .slice(0, 3);
    target.innerHTML = sig.map(renderWritingCard).join('');
  }

  /* Render Selected Work as cover-style cards (used on Writing page) */
  function renderSelectedWork(target) {
    if (!target || !window.SITE_DATA) return;
    const sig = (window.SITE_DATA.publications || [])
      .filter(function (i) { return i.signature; });
    target.innerHTML = sig.map(renderCoverCard).join('');
  }

  // Asset prefix: if we're on a nested page (e.g. /publications/index.html),
  // asset paths in the data file (which are root-relative like "assets/...")
  // need a "../" prefix per depth level. Detect by reading the stylesheet link.
  function getAssetPrefix() {
    const link = document.querySelector('link[rel="stylesheet"][href*="assets/css/styles.css"]');
    if (!link) return '';
    return link.getAttribute('href').replace(/assets\/css\/styles\.css.*$/, '');
  }

  function renderCoverCard(item) {
    const prefix = getAssetPrefix();
    const venue = item.publisher || '';
    const typeLabel = labelForType(item.type);
    const date = formatDate(item.date);
    const coverUrl = item.cover_image ? prefix + item.cover_image : null;
    const cover = coverUrl
      ? '<div class="cover-art" style="background-image: url(\'' + coverUrl +
        '\');" role="img" aria-label="' + escapeHtml(item.title) + ' cover"></div>'
      : '<div class="cover-art cover-art-placeholder">' +
        '<div class="cover-art-pub">' + escapeHtml(venue) + '</div>' +
        '<div class="cover-art-title">' + escapeHtml(item.title) + '</div>' +
        '<div class="cover-art-date">' + date + '</div>' +
        '</div>';
    return '<a href="' + (item.url || '#') + '" class="cover-card" target="_blank" rel="noopener">' +
      cover +
      '<div class="cover-card-meta">' +
      '<span class="cover-card-type">' + typeLabel + '</span>' +
      '<span class="cover-card-date">' + date + '</span>' +
      '</div>' +
      '<h3 class="cover-card-title">' + escapeHtml(item.title) + '</h3>' +
      '<div class="cover-card-publisher">' + escapeHtml(venue) + '</div>' +
      '</a>';
  }

  /* Inquiry router (Contact page)
     -------------------------------------------------------- */
  function initInquiryRouter() {
    const router = document.querySelector('.inquiry-router');
    if (!router) return;
    const buttons = router.querySelectorAll('.inquiry-button');
    const panes = document.querySelectorAll('.inquiry-pane');
    function setActive(target) {
      buttons.forEach(function (b) { b.classList.toggle('active', b.dataset.inquiry === target); });
      panes.forEach(function (p) { p.classList.toggle('active', p.dataset.pane === target); });
    }
    buttons.forEach(function (b) {
      b.addEventListener('click', function () { setActive(b.dataset.inquiry); });
    });
    // pre-select if hash present
    const hash = (location.hash || '').replace('#', '');
    if (hash) setActive(hash);
  }

  /* Form validation
     -------------------------------------------------------- */
  function initForms() {
    document.querySelectorAll('form[data-validate]').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        let ok = true;
        form.querySelectorAll('[required]').forEach(function (field) {
          const wrap = field.closest('.form-field');
          let valid = !!field.value.trim();
          if (field.type === 'email') valid = valid && /\S+@\S+\.\S+/.test(field.value);
          if (wrap) {
            wrap.classList.toggle('has-error', !valid);
            const errEl = wrap.querySelector('.form-error');
            if (errEl) errEl.style.display = valid ? 'none' : 'block';
          }
          if (!valid) ok = false;
        });
        if (ok) {
          const success = document.createElement('div');
          success.className = 'form-success';
          success.textContent = (form.dataset.successMessage || 'Thanks — message received. Replies typically come within 2–5 business days.');
          form.replaceWith(success);
        }
      });
    });
  }

  /* Newsletter form
     -------------------------------------------------------- */
  function initNewsletterForms() {
    document.querySelectorAll('form[data-newsletter]').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        const email = form.querySelector('input[type="email"]');
        if (!email) return;
        if (!/\S+@\S+\.\S+/.test(email.value)) {
          email.style.outline = '2px solid var(--accent)';
          return;
        }
        const success = document.createElement('div');
        success.className = 'form-success';
        success.style.maxWidth = '520px';
        success.style.margin = '0 auto';
        success.textContent = 'Thanks — you\'re on the list.';
        form.replaceWith(success);
      });
    });
  }

  /* Photo lightbox (gallery viewer)
     -------------------------------------------------------- */
  function initPhotoLightbox() {
    const cards = Array.from(document.querySelectorAll('.photo-card[href]'));
    if (cards.length === 0) return;

    const lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', 'Photo viewer');
    lb.hidden = true;
    lb.innerHTML =
      '<button class="lightbox-close" aria-label="Close">×</button>' +
      '<button class="lightbox-prev" aria-label="Previous photo">‹</button>' +
      '<button class="lightbox-next" aria-label="Next photo">›</button>' +
      '<figure class="lightbox-figure">' +
      '<img src="" alt="">' +
      '<figcaption></figcaption>' +
      '</figure>' +
      '<div class="lightbox-counter"></div>';
    document.body.appendChild(lb);

    const img = lb.querySelector('img');
    const cap = lb.querySelector('figcaption');
    const counter = lb.querySelector('.lightbox-counter');

    let currentIndex = 0;

    function show(idx) {
      if (idx < 0) idx = cards.length - 1;
      if (idx >= cards.length) idx = 0;
      currentIndex = idx;
      const card = cards[idx];
      const url = card.getAttribute('href');
      const captionEl = card.querySelector('.photo-caption');
      const frameEl = card.querySelector('.photo-frame');
      const caption = captionEl ? captionEl.textContent : '';
      const altText = (frameEl && frameEl.getAttribute('aria-label')) || caption;
      img.src = url;
      img.alt = altText;
      cap.textContent = caption;
      counter.textContent = (idx + 1) + ' / ' + cards.length;
      // Preload neighbors so navigation feels instant
      const next = cards[(idx + 1) % cards.length];
      const prev = cards[(idx - 1 + cards.length) % cards.length];
      [next, prev].forEach(function (c) {
        if (c) { (new Image()).src = c.getAttribute('href'); }
      });
    }

    function open(idx) {
      show(idx);
      lb.hidden = false;
      document.body.style.overflow = 'hidden';
    }
    function close() {
      lb.hidden = true;
      document.body.style.overflow = '';
      img.src = ''; // free memory
    }

    cards.forEach(function (card, i) {
      card.addEventListener('click', function (e) {
        e.preventDefault();
        open(i);
      });
    });

    lb.querySelector('.lightbox-close').addEventListener('click', close);
    lb.querySelector('.lightbox-prev').addEventListener('click', function () { show(currentIndex - 1); });
    lb.querySelector('.lightbox-next').addEventListener('click', function () { show(currentIndex + 1); });

    // Click outside the figure closes
    lb.addEventListener('click', function (e) {
      if (e.target === lb) close();
    });

    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') show(currentIndex - 1);
      else if (e.key === 'ArrowRight') show(currentIndex + 1);
    });
  }

  /* Smooth scroll for anchor links
     -------------------------------------------------------- */
  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        const id = a.getAttribute('href');
        if (id.length <= 1) return;
        const target = document.querySelector(id);
        if (!target) return;
        e.preventDefault();
        const offset = 70;
        const top = target.getBoundingClientRect().top + window.scrollY - offset;
        window.scrollTo({ top: top, behavior: 'smooth' });
      });
    });
  }

  /* Date formatting
     -------------------------------------------------------- */
  function formatDate(d) {
    if (!d) return '';
    const dt = new Date(d + 'T00:00:00');
    if (isNaN(dt.getTime())) return d;
    return dt.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  /* Topic page coverage band (outlet logos for clips tagged with topic)
     -------------------------------------------------------- */
  function renderTopicCoverage(target, slug) {
    if (!target || !window.SITE_DATA || !slug) return;
    const counts = {};
    window.SITE_DATA.pressClips.forEach(function (c) {
      if (!c.topics || !c.topics.includes(slug)) return;
      if (!c.tier1) return;
      counts[c.outlet] = (counts[c.outlet] || 0) + 1;
    });
    const sorted = Object.entries(counts).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 12);
    if (sorted.length === 0) {
      target.innerHTML = '<span class="muted small">Coverage data tagged at site launch.</span>';
      return;
    }
    target.innerHTML = sorted.map(function (entry) {
      return '<span class="outlet-mark">' + entry[0] + '</span>';
    }).join('');
  }

  /* Topic page essential reading
     -------------------------------------------------------- */
  function renderTopicEssential(target, slug) {
    if (!target || !window.SITE_DATA || !slug) return;
    const items = window.SITE_DATA.writingItems.filter(function (i) {
      return i.topics && i.topics.includes(slug);
    });
    if (items.length === 0) {
      target.innerHTML = '<p class="muted">Essential reading for this topic populated at site launch.</p>';
      return;
    }
    target.innerHTML = items.map(renderWritingCard).join('');
  }

  /* Init
     -------------------------------------------------------- */
  document.addEventListener('DOMContentLoaded', function () {
    initMobileNav();
    initHeaderScroll();
    initActiveNav();
    initSmoothScroll();
    initInquiryRouter();
    initForms();
    initNewsletterForms();
    initPhotoLightbox();

    // Page-specific renders
    const logoWall = document.querySelector('[data-logo-wall]');
    if (logoWall) renderLogoWall(logoWall);

    const recentWork = document.querySelector('[data-recent-work]');
    if (recentWork) renderRecentWork(recentWork);

    document.querySelectorAll('[data-selected-work]').forEach(renderSelectedWork);

    renderTopicTilesCounts();

    initPressFilters();
    initWritingFilters();

    document.querySelectorAll('[data-topic-coverage]').forEach(function (t) {
      renderTopicCoverage(t, t.dataset.topicCoverage);
    });
    document.querySelectorAll('[data-topic-essential]').forEach(function (t) {
      renderTopicEssential(t, t.dataset.topicEssential);
    });

    // Stats values for press page (run after data is ready)
    document.querySelectorAll('[data-stat]').forEach(function (el) {
      const what = el.dataset.stat;
      if (what === 'total-mentions') el.textContent = String(window.SITE_DATA.pressClips.length);
      else if (what === 'unique-outlets') {
        const set = new Set(window.SITE_DATA.pressClips.map(function (c) { return c.outlet; }));
        el.textContent = String(set.size);
      }
    });
  });
})();
