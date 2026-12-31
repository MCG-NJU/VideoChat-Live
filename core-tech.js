(() => {
  const tabs = [...document.querySelectorAll('.core-tech-tab')];
  const panels = [...document.querySelectorAll('.core-tech-view')];
  if (!tabs.length || !panels.length) return;

  function select(viewId, moveFocus = false) {
    tabs.forEach(tab => {
      const active = tab.dataset.techView === viewId;
      tab.classList.toggle('is-active', active);
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      if (active && moveFocus) tab.focus({ preventScroll: true });
    });
    panels.forEach(panel => {
      const active = panel.id === `tech-${viewId}`;
      panel.hidden = !active;
      panel.classList.toggle('is-active', active);
    });
  }

  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => select(tab.dataset.techView));
    tab.addEventListener('keydown', event => {
      const positions = { ArrowLeft: index - 1, ArrowRight: index + 1, Home: 0, End: tabs.length - 1 };
      if (!(event.key in positions)) return;
      event.preventDefault();
      const target = tabs[(positions[event.key] + tabs.length) % tabs.length];
      select(target.dataset.techView, true);
    });
  });
})();
