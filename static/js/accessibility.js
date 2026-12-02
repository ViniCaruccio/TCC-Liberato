document.addEventListener('DOMContentLoaded', () => {
  const root = document.documentElement;
  const btnContrast = document.getElementById('btn-contrast');
  const btnIncrease = document.getElementById('btn-font-increase');
  const btnDecrease = document.getElementById('btn-font-decrease');
  const btnReset = document.getElementById('btn-font-reset');
  const announcer = document.getElementById('a11y-announcer');

  function announce(message) {
    if (announcer) {
      announcer.textContent = '';
      setTimeout(() => { announcer.textContent = message; }, 50);
    }
  }

  // 1. Controle de Alto Contraste
  const savedTheme = localStorage.getItem('a11y-theme');
  if (savedTheme === 'high-contrast') {
    root.setAttribute('data-theme', 'high-contrast');
    if (btnContrast) btnContrast.setAttribute('aria-pressed', 'true');
  }

  if (btnContrast) {
    btnContrast.addEventListener('click', () => {
      const isHighContrast = root.getAttribute('data-theme') === 'high-contrast';
      if (isHighContrast) {
        root.setAttribute('data-theme', 'default');
        localStorage.setItem('a11y-theme', 'default');
        btnContrast.setAttribute('aria-pressed', 'false');
        announce('Modo de alto contraste desativado.');
      } else {
        root.setAttribute('data-theme', 'high-contrast');
        localStorage.setItem('a11y-theme', 'high-contrast');
        btnContrast.setAttribute('aria-pressed', 'true');
        announce('Modo de alto contraste ativado.');
      }
    });
  }

  // 2. Controle de Escala de Fonte (de 0.9x até 1.5x)
  let currentScale = parseFloat(localStorage.getItem('a11y-font-scale')) || 1;
  root.style.setProperty('--font-scale', currentScale);

  function updateFontScale(newScale, label) {
    currentScale = Math.min(Math.max(newScale, 0.9), 1.5);
    root.style.setProperty('--font-scale', currentScale.toFixed(2));
    localStorage.setItem('a11y-font-scale', currentScale.toFixed(2));
    announce(`Tamanho da fonte ${label}. Escala atual: ${Math.round(currentScale * 100)}%.`);
  }

  if (btnIncrease) btnIncrease.addEventListener('click', () => updateFontScale(currentScale + 0.1, 'aumentado'));
  if (btnDecrease) btnDecrease.addEventListener('click', () => updateFontScale(currentScale - 0.1, 'diminuído'));
  if (btnReset) btnReset.addEventListener('click', () => updateFontScale(1, 'restaurado ao padrão'));
});