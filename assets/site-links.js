// Points every [data-site] link at the address set in site-config.js, then maps old one-page anchors
// (makrens.com/#sidey and friends) to the Sidey page. Runs after the page has loaded; links work without it.
(() => {
  const sites = window.MAKRENS_SITES || {};
  document.querySelectorAll('a[data-site]').forEach(a => {
    const base = sites[a.dataset.site]; if (!base) return;
    a.setAttribute('href', base + (a.dataset.path || ''));
  });
  const old = document.documentElement.dataset.legacyAnchors;
  if (old === 'parent' && location.hash && sites.sidey) {
    const h = location.hash.slice(1);
    const moved = ['sidey','how','trust','faq','help','journey','grows','scope','forms','obstacles','believe','bandone'];
    if (moved.includes(h)) location.replace(sites.sidey + '#' + h);
  }
})();
