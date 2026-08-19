(function () {
  var root = document.documentElement;
  var toggle = document.getElementById('theme-toggle');
  var icon = document.getElementById('theme-icon');
  var sunPath = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/>';
  var moonPath = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z"/>';

  var prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  var stored = null;
  try { stored = localStorage.getItem('theme'); } catch (e) { stored = null; }
  var current = stored || (prefersDark ? 'dark' : 'light');
  applyTheme(current);

  function applyTheme(mode) {
    root.setAttribute('data-theme', mode);
    if (icon) icon.innerHTML = mode === 'dark' ? moonPath : sunPath;
  }

  if (toggle) {
    toggle.addEventListener('click', function () {
      current = current === 'dark' ? 'light' : 'dark';
      applyTheme(current);
      try { localStorage.setItem('theme', current); } catch (e) {}
    });
  }

  var page = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.dock-item').forEach(function (item) {
    if (item.getAttribute('href') === page) item.classList.add('active');
  });
})();