import express from 'express';
import path from 'path';
import { fileURLToPath } from 'url';
import fs from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());
app.use(express.static(path.join(__dirname, '..', 'public')));

const ordersFilePath = path.join(__dirname, 'orders.json');

app.get('/api/menu', (req, res) => {
  const menu = JSON.parse(
    fs.readFileSync(path.join(__dirname, 'menu.json'), 'utf-8')
  );
  res.json(menu);
});

app.post('/api/orders', (req, res) => {
  const { items, customer } = req.body || {};
  if (!Array.isArray(items) || !customer || !customer.name || !customer.phone || !customer.address) {
    return res.status(400).json({ error: 'Неверные данные заказа' });
  }

  const order = {
    id: Date.now().toString(),
    createdAt: new Date().toISOString(),
    items,
    customer
  };

  let orders = [];
  try {
    if (fs.existsSync(ordersFilePath)) {
      orders = JSON.parse(fs.readFileSync(ordersFilePath, 'utf-8'));
    }
  } catch (e) {
    orders = [];
  }

  orders.push(order);
  fs.writeFileSync(ordersFilePath, JSON.stringify(orders, null, 2), 'utf-8');
  res.status(201).json({ ok: true, orderId: order.id });
});

app.get('/api/orders', (req, res) => {
  if (!fs.existsSync(ordersFilePath)) return res.json([]);
  const orders = JSON.parse(fs.readFileSync(ordersFilePath, 'utf-8'));
  res.json(orders);
});

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, '..', 'public', 'index.html'));
});

app.listen(PORT, () => {
  console.log(`Server listening on http://localhost:${PORT}`);
});

