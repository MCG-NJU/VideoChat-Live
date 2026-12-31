(() => {
  const video = document.querySelector('#hero-demo-video');
  const buttons = [...document.querySelectorAll('.demo-switch')];
  if (!video || !buttons.length) return;

  const demos = {
    proactive: {
      label: 'VideoChat-Live Proactive Interaction demo',
      src: 'demo/out/videochat-live-preview.mp4',
      poster: 'demo/out/videochat-live-preview-cover.png',
    },
    skydive: {
      label: 'VideoChat-Live Skydive Style demo',
      src: 'demo/out/videochat-live-skydive-style.mp4',
      poster: 'demo/out/videochat-live-skydive-style-cover.png',
    },
  };

  function select(name, play = false) {
    const demo = demos[name] || demos.proactive;
    buttons.forEach(button => {
      const active = button.dataset.demo === name;
      button.classList.toggle('active', active);
      button.setAttribute('aria-pressed', String(active));
    });
    if (video.getAttribute('src') !== demo.src) {
      video.pause();
      video.setAttribute('src', demo.src);
      video.setAttribute('poster', demo.poster);
      video.setAttribute('aria-label', demo.label);
      video.load();
    }
    if (play) video.play().catch(() => {});
  }

  buttons.forEach(button => button.addEventListener('click', () => select(button.dataset.demo, true)));
})();
