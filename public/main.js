const state = {
  menu: [],
  cart: new Map()
};

async function fetchMenu() {
  const res = await fetch('/api/menu');
  state.menu = await res.json();
}

function formatPrice(value) {
  return `${value}₽`;
}

function renderMenu() {
  const grid = document.getElementById('menuGrid');
  grid.innerHTML = '';
  state.menu.forEach(item => {
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `
      <img src="${item.image}" alt="${item.name}" onerror="this.src='data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'400\' height=\'300\'><rect width=\'100%\' height=\'100%\' fill=\'#f8fafc\'/><text x=\'50%\' y=\'50%\' dominant-baseline=\'middle\' text-anchor=\'middle\' fill=\'#94a3b8\' font-size=\'16\'>Нет изображения</text></svg>`)}'" />
      <div class="title">${item.name}</div>
      <div class="desc">${item.description}</div>
      <div class="row">
        <div>${formatPrice(item.price)}</div>
        <button class="btn" data-add="${item.id}">В корзину</button>
      </div>
    `;
    grid.appendChild(card);
  });

  grid.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-add]');
    if (!btn) return;
    const id = btn.getAttribute('data-add');
    const item = state.menu.find(x => x.id === id);
    const current = state.cart.get(id) || { item, qty: 0 };
    current.qty += 1;
    state.cart.set(id, current);
    renderCart();
  });
}

function renderCart() {
  const cartItems = document.getElementById('cartItems');
  const goCheckout = document.getElementById('goCheckout');
  const cartTotal = document.getElementById('cartTotal');

  if (state.cart.size === 0) {
    cartItems.classList.add('empty');
    cartItems.textContent = 'Корзина пуста';
    goCheckout.disabled = true;
    cartTotal.textContent = '0₽';
    return;
  }

  cartItems.classList.remove('empty');
  cartItems.innerHTML = '';
  let total = 0;
  for (const { item, qty } of state.cart.values()) {
    total += item.price * qty;
    const row = document.createElement('div');
    row.className = 'cart-item';
    row.innerHTML = `
      <div class="name">${item.name}</div>
      <div class="qty">
        <button class="btn" data-dec="${item.id}">−</button>
        <span>${qty}</span>
        <button class="btn" data-inc="${item.id}">+</button>
      </div>
      <div class="price">${formatPrice(item.price * qty)}</div>
      <button class="btn" data-del="${item.id}">×</button>
    `;
    cartItems.appendChild(row);
  }
  cartTotal.textContent = formatPrice(total);
  goCheckout.disabled = false;

  cartItems.onclick = (e) => {
    const dec = e.target.closest('[data-dec]');
    const inc = e.target.closest('[data-inc]');
    const del = e.target.closest('[data-del]');
    const id = dec?.dataset.dec || inc?.dataset.inc || del?.dataset.del;
    if (!id) return;
    const entry = state.cart.get(id);
    if (!entry) return;
    if (inc) entry.qty += 1;
    if (dec) entry.qty = Math.max(0, entry.qty - 1);
    if (del || entry.qty === 0) state.cart.delete(id); else state.cart.set(id, entry);
    renderCart();
  };
}

function wireCheckout() {
  const form = document.getElementById('checkoutForm');
  const goCheckout = document.getElementById('goCheckout');
  const status = document.getElementById('orderStatus');
  goCheckout.addEventListener('click', () => {
    document.getElementById('checkout').scrollIntoView({ behavior: 'smooth' });
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    status.textContent = 'Отправляем заказ…';
    const formData = new FormData(form);
    const customer = {
      name: formData.get('name')?.toString().trim(),
      phone: formData.get('phone')?.toString().trim(),
      address: formData.get('address')?.toString().trim(),
      comment: formData.get('comment')?.toString().trim() || ''
    };
    const items = Array.from(state.cart.values()).map(({ item, qty }) => ({ id: item.id, qty }));
    if (items.length === 0) {
      status.textContent = 'Добавьте товары в корзину';
      return;
    }
    try {
      const res = await fetch('/api/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ items, customer })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data?.error || 'Ошибка');
      status.textContent = `Спасибо! Заказ №${data.orderId} принят.`;
      state.cart.clear();
      renderCart();
      form.reset();
      window.location.hash = '#menu';
    } catch (err) {
      status.textContent = 'Не удалось оформить заказ. Попробуйте ещё раз.';
    }
  });
}

(async function init() {
  await fetchMenu();
  renderMenu();
  renderCart();
  wireCheckout();
})();

