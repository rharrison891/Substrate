const previousHeadings = ['#solid-foundations-for-wpf-development',
  '#native-wpf-less-infrastructure', '#install-in-your-wpf-project'];
if (location.pathname === '/' && previousHeadings.includes(location.hash)) {
  location.replace('/documentation/preview-2/' + location.search + location.hash);
}

for (const button of document.querySelectorAll('figure button')) {
  if (!navigator.clipboard) continue;
  button.hidden = false;
  button.onclick = async () => {
    const code = button.closest('figure').querySelector('code');
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = 'Copied';
    } catch {
      window.getSelection().selectAllChildren(code);
      button.textContent = 'Selected';
    }
    setTimeout(() => button.textContent = 'Copy', 2000);
  };
}
