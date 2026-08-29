/**
 * main.js - Comportamentos interativos com foco em Acessibilidade (NBR 17225)
 */

document.addEventListener('DOMContentLoaded', () => {
  let cartCount = 0;

  const buyButtons = document.querySelectorAll('.btn-buy');
  const cartCounter = document.getElementById('cart-counter');
  const cartButton = document.getElementById('cart-button');
  const ariaAnnouncer = document.getElementById('aria-announcer');

  /**
   * Atualiza o carrinho e notifica usuários de tecnologias assistivas
   * @param {string} productName - Nome do produto adicionado
   */
  function handleAddToCart(productName) {
    cartCount += 1;
    
    // 1. Atualiza visualmente o contador
    cartCounter.textContent = cartCount;

    // 2. Atualiza os atributos de acessibilidade (ARIA)
    const cartText = `Carrinho de compras, ${cartCount} ${cartCount === 1 ? 'item' : 'itens'}`;
    cartButton.setAttribute('aria-label', cartText);

    // 3. Avisa via áudio leitores de tela sem interromper a navegação
    announceToScreenReader(`${productName} foi adicionado ao carrinho com sucesso.`);
  }

  /**
   * Envia mensagens para o container live do leitor de tela
   * @param {string} message - Mensagem a ser lida
   */
  function announceToScreenReader(message) {
    if (ariaAnnouncer) {
      ariaAnnouncer.textContent = ''; // Limpa anterior
      setTimeout(() => {
        ariaAnnouncer.textContent = message;
      }, 100);
    }
  }

  // Adiciona evento de clique a todos os botões de compra
  buyButtons.forEach(button => {
    button.addEventListener('click', (event) => {
      const productName = event.target.getAttribute('data-product-name');
      handleAddToCart(productName);
    });
  });
});