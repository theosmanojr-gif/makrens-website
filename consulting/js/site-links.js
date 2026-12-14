// Cross-site destinations for the Consulting site. Preview default: one host. Before launch set the approved addresses.
(() => {
  const sites = { parent: '/', sidey: '/sidey/' }; // launch: parent 'https://makrens.com/', sidey 'https://makrens.com/sidey/'
  document.querySelectorAll('a[data-site]').forEach(a => { const b = sites[a.dataset.site]; if (b) a.setAttribute('href', b + (a.dataset.path || '')); });
})();
