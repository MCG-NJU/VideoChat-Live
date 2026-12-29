(() => {
  const button = document.getElementById('citation-copy');
  const source = document.getElementById('citation-bibtex');
  const status = document.getElementById('citation-copy-status');
  if (!button || !source || !status) return;

  button.addEventListener('click', async () => {
    const text = source.textContent.trim();
    try {
      await navigator.clipboard.writeText(text);
      status.textContent = 'Copied';
    } catch (error) {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(source);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Select and copy';
    }
    window.setTimeout(() => { status.textContent = ''; }, 2200);
  });
})();
