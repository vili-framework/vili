try {
  const kept = localStorage.getItem('vili.theme');
  if (kept === 'light' || kept === 'dark') document.documentElement.dataset.theme = kept;
} catch {
  // Storage unavailable: follow system color scheme.
}
