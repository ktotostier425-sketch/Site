// Cart Logic
let cart = JSON.parse(localStorage.getItem('fishing_cart')) || [];

function saveCart() {
    localStorage.setItem('fishing_cart', JSON.stringify(cart));
    updateCartUI();
}

function updateCartUI() {
    const countEl = document.getElementById('cart-count');
    if (countEl) {
        countEl.textContent = cart.reduce((sum, item) => sum + item.quantity, 0);
    }

    const itemsContainer = document.getElementById('cart-items');
    const totalEl = document.getElementById('cart-total');

    if (itemsContainer && totalEl) {
        itemsContainer.innerHTML = '';
        let total = 0;

        if (cart.length === 0) {
            itemsContainer.innerHTML = '<p style="color:var(--text-secondary)">Your cart is empty.</p>';
        } else {
            cart.forEach((item, index) => {
                total += item.price * item.quantity;
                itemsContainer.innerHTML += `
                    <div class="cart-item fade-in" style="animation-delay: ${index * 0.1}s">
                        <div class="cart-item-info">
                            <h4>${item.name}</h4>
                            <p style="color:var(--text-secondary)">$${item.price.toFixed(2)}</p>
                        </div>
                        <div class="cart-controls">
                            <button class="qty-btn" onclick="updateQty(${item.id}, -1)">-</button>
                            <span>${item.quantity}</span>
                            <button class="qty-btn" onclick="updateQty(${item.id}, 1)">+</button>
                            <button class="btn-text" style="color:var(--error); margin-left:1rem" onclick="removeItem(${item.id})">Remove</button>
                        </div>
                    </div>
                `;
            });
        }
        totalEl.textContent = `$${total.toFixed(2)}`;
    }
}

function addToCart(id, name, price) {
    const existing = cart.find(i => i.id === id);
    if (existing) {
        existing.quantity += 1;
    } else {
        cart.push({ id, name, price, quantity: 1 });
    }
    saveCart();
    // visual feedback could be added here
}

function updateQty(id, change) {
    const item = cart.find(i => i.id === id);
    if (item) {
        item.quantity += change;
        if (item.quantity <= 0) {
            cart = cart.filter(i => i.id !== id);
        }
        saveCart();
    }
}

function removeItem(id) {
    cart = cart.filter(i => i.id !== id);
    saveCart();
}

async function checkout() {
    if (cart.length === 0) return alert('Cart is empty');

    const name = document.getElementById('cust-name').value;
    const phone = document.getElementById('cust-phone').value;
    const email = document.getElementById('cust-email').value;

    if(!name || !phone || !email) return alert('Please fill all fields');

    const items = cart.map(i => ({ product_id: i.id, quantity: i.quantity }));

    try {
        const res = await fetch('/orders/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                customer_name: name,
                customer_phone: phone,
                customer_email: email,
                items: items
            })
        });

        if (res.ok) {
            alert('Order placed successfully! Check your email.');
            cart = [];
            saveCart();
            window.location.href = '/catalog';
        } else {
            const err = await res.json();
            alert('Error placing order: ' + (err.detail || 'Unknown error'));
        }
    } catch (e) {
        console.error(e);
        alert('Failed to place order');
    }
}

// Auth Logic
function switchTab(tab) {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.auth-form').forEach(f => f.classList.remove('active'));

    if(tab === 'login') {
        document.querySelector('.tab-btn:nth-child(1)').classList.add('active');
        document.getElementById('login-form').classList.add('active');
    } else {
        document.querySelector('.tab-btn:nth-child(2)').classList.add('active');
        document.getElementById('register-form').classList.add('active');
    }
}

async function handleLogin(e) {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const pass = document.getElementById('login-password').value;

    const formData = new FormData();
    formData.append('username', email);
    formData.append('password', pass);

    try {
        const res = await fetch('/auth/login', {
            method: 'POST',
            body: formData
        });
        if(res.ok) {
            window.location.href = '/';
        } else {
            document.getElementById('login-error').textContent = 'Invalid credentials';
        }
    } catch(err) {
        document.getElementById('login-error').textContent = 'Network error';
    }
}

async function handleRegister(e) {
    e.preventDefault();
    const email = document.getElementById('reg-email').value;
    const pass = document.getElementById('reg-password').value;

    try {
        const res = await fetch('/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: email, password: pass })
        });
        if(res.ok) {
            window.location.href = '/';
        } else {
            const err = await res.json();
            document.getElementById('reg-error').textContent = err.detail || 'Registration failed';
        }
    } catch(err) {
        document.getElementById('reg-error').textContent = 'Network error';
    }
}

async function logout() {
    await fetch('/auth/logout', { method: 'POST' });
    window.location.reload();
}

// Init
document.addEventListener('DOMContentLoaded', updateCartUI);
