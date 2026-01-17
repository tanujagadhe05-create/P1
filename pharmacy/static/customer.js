// Load cart from localStorage
let cart = JSON.parse(localStorage.getItem('cart')) || [];
let customerData = null;

// Show content section
function showSection(sectionId) {
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => section.classList.remove('active'));
    
    const menuItems = document.querySelectorAll('.menu-item');
    menuItems.forEach(item => item.classList.remove('active'));
    
    document.getElementById(sectionId).classList.add('active');
    event.target.closest('.menu-item').classList.add('active');
    
    // Load section-specific data
    if (sectionId === 'medicines') {
        displayMedicinesForOrder();
    } else if (sectionId === 'orders') {
        loadOrders();
    } else if (sectionId === 'refills') {
        displayRefillMedicines();
    }
}

// Display medicines for ordering
function displayMedicinesForOrder() {
    fetch('/api/medicines/search/?q=')
        .then(response => response.json())
        .then(data => {
            const searchResults = document.getElementById('searchResults');
            searchResults.innerHTML = '';
            
            data.medicines.forEach(medicine => {
                searchResults.innerHTML += `
                    <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 10px; display: grid; grid-template-columns: 2fr 1fr 1fr auto; gap: 15px; align-items: center;">
                        <div>
                            <strong>${medicine.name}</strong>
                            <p style="margin: 5px 0; color: #666; font-size: 14px;">${medicine.category} | ${medicine.dosage}</p>
                        </div>
                        <div>₹${medicine.price}</div>
                        <div>Stock: ${medicine.stock}</div>
                        <button class="btn btn-primary" onclick="addToCart(${medicine.id}, '${medicine.name}', ${medicine.price})" 
                                ${!medicine.in_stock ? 'disabled' : ''}>Add</button>
                    </div>
                `;
            });
            
            updateCartDisplay();
        });
}

// Add medicine to cart
function addToCart(medicineId, medicineName, price) {
    const existingItem = cart.find(item => item.id === medicineId);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            id: medicineId,
            name: medicineName,
            price: price,
            quantity: 1
        });
    }
    
    updateCartDisplay();
    localStorage.setItem('cart', JSON.stringify(cart));
    showNotification(`${medicineName} added to cart!`);
}

// Remove from cart
function removeFromCart(medicineId) {
    cart = cart.filter(item => item.id !== medicineId);
    updateCartDisplay();
    localStorage.setItem('cart', JSON.stringify(cart));
}

// Update cart quantity
function updateCartQuantity(medicineId, quantity) {
    const item = cart.find(item => item.id === medicineId);
    if (item) {
        item.quantity = Math.max(1, parseInt(quantity));
        updateCartDisplay();
        localStorage.setItem('cart', JSON.stringify(cart));
    }
}

// Update cart display
function updateCartDisplay() {
    const cartItemsList = document.getElementById('cartItemsList');
    const cartTotal = document.getElementById('cartTotal');
    
    if (cart.length === 0) {
        cartItemsList.innerHTML = '<p style="padding: 20px; text-align: center; color: #999;">Your cart is empty</p>';
        cartTotal.textContent = '0';
        return;
    }
    
    let total = 0;
    cartItemsList.innerHTML = '';
    
    cart.forEach(item => {
        const itemTotal = item.price * item.quantity;
        total += itemTotal;
        
        cartItemsList.innerHTML += `
            <div class="cart-item">
                <div class="cart-item-name">${item.name}</div>
                <div>₹${item.price}</div>
                <div>
                    <input type="number" class="quantity-input" value="${item.quantity}" 
                           onchange="updateCartQuantity(${item.id}, this.value)" min="1">
                </div>
                <div style="text-align: right;">
                    ₹${itemTotal.toFixed(2)}
                    <button class="btn btn-danger" onclick="removeFromCart(${item.id})" style="display: block; margin-top: 5px; padding: 5px 10px; font-size: 12px;">Remove</button>
                </div>
            </div>
        `;
    });
    
    cartTotal.textContent = total.toFixed(2);
}

// Proceed to checkout
function proceedToCheckout() {
    if (cart.length === 0) {
        alert('Your cart is empty!');
        return;
    }
    
    const deliveryAddress = prompt('Enter delivery address:');
    if (!deliveryAddress) return;
    
    const notes = prompt('Any special notes? (optional):', '');
    
    const items = cart.map(item => ({
        medicine_id: item.id,
        quantity: item.quantity
    }));
    
    const data = {
        items: items,
        delivery_address: deliveryAddress,
        notes: notes || ''
    };
    
    fetch('/api/orders/create/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            cart = [];
            localStorage.removeItem('cart');
            updateCartDisplay();
            alert(`Order placed successfully!\nOrder ID: #${data.order_id}\nTracking Number: ${data.tracking_number}\nTotal: ₹${data.total_amount}`);
            showSection('orders');
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Error placing order');
    });
}

// Search medicines for customer
function customerSearchMedicines() {
    const query = document.getElementById('medicineSearch').value;
    
    if (!query.trim()) {
        displayMedicinesForOrder();
        return;
    }
    
    fetch(`/api/medicines/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            const searchResults = document.getElementById('searchResults');
            searchResults.innerHTML = '';
            
            if (data.medicines.length === 0) {
                searchResults.innerHTML = '<p style="padding: 20px; text-align: center; color: #999;">No medicines found</p>';
                return;
            }
            
            data.medicines.forEach(medicine => {
                searchResults.innerHTML += `
                    <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 10px; display: grid; grid-template-columns: 2fr 1fr 1fr auto; gap: 15px; align-items: center;">
                        <div>
                            <strong>${medicine.name}</strong>
                            <p style="margin: 5px 0; color: #666; font-size: 14px;">${medicine.category} | ${medicine.dosage}</p>
                            ${medicine.prescription_required ? '<span class="prescription-badge">Rx Required</span>' : ''}
                        </div>
                        <div>₹${medicine.price}</div>
                        <div>Stock: ${medicine.stock}</div>
                        <button class="btn btn-primary" onclick="addToCart(${medicine.id}, '${medicine.name}', ${medicine.price})" 
                                ${!medicine.in_stock ? 'disabled' : ''}>Add</button>
                    </div>
                `;
            });
        });
}

// Load customer orders
function loadOrders() {
    const ordersList = document.getElementById('ordersList');
    ordersList.innerHTML = '<p style="text-align: center;">Loading orders...</p>';
    
    // Orders will be displayed from the template data
    // This function is for additional dynamic loading if needed
}

// Search refill medicines
function searchRefillMedicines() {
    const query = document.getElementById('refillSearch').value;
    
    fetch(`/api/medicines/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            const refillList = document.getElementById('refillList');
            refillList.innerHTML = '';
            
            if (data.medicines.length === 0) {
                refillList.innerHTML = '<p style="padding: 20px; text-align: center; color: #999;">No medicines found</p>';
                return;
            }
            
            data.medicines.forEach(medicine => {
                refillList.innerHTML += `
                    <div class="refill-card">
                        <div style="display: grid; grid-template-columns: 1fr 1fr auto; gap: 20px; align-items: center;">
                            <div>
                                <strong>${medicine.name}</strong>
                                <p style="margin: 5px 0; color: #666; font-size: 14px;">${medicine.dosage}</p>
                            </div>
                            <input type="number" id="refillQty_${medicine.id}" value="1" min="1" style="padding: 8px; border: 1px solid #ddd; border-radius: 4px;">
                            <button class="btn btn-success" onclick="requestRefill(${medicine.id})">
                                <i class="fas fa-sync"></i> Request Refill
                            </button>
                        </div>
                    </div>
                `;
            });
        });
}

// Request refill
function requestRefill(medicineId) {
    const quantity = parseInt(document.getElementById(`refillQty_${medicineId}`).value);
    
    if (quantity <= 0) {
        alert('Please enter a valid quantity');
        return;
    }
    
    const data = {
        medicine_id: medicineId,
        quantity: quantity
    };
    
    fetch('/api/refills/create/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert(data.message);
            document.getElementById(`refillQty_${medicineId}`).value = '1';
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Error requesting refill');
    });
}

// Track order
function trackOrder() {
    const trackingNumber = document.getElementById('trackingNumber').value;
    
    if (!trackingNumber.trim()) {
        alert('Please enter an order ID or tracking number');
        return;
    }
    
    const orderId = trackingNumber.replace(/[^0-9]/g, '');
    
    fetch(`/api/orders/${orderId}/status/`)
        .then(response => response.json())
        .then(data => {
            const trackingInfo = document.getElementById('trackingInfo');
            
            const statusColor = {
                'Pending': '#ffc107',
                'Confirmed': '#17a2b8',
                'Packed': '#6c63ff',
                'In Transit': '#ff6b6b',
                'Delivered': '#28a745'
            };
            
            trackingInfo.innerHTML = `
                <div style="background: #f8f9fa; padding: 30px; border-radius: 8px;">
                    <h3>Order #${data.order_id}</h3>
                    <div style="margin: 20px 0;">
                        <strong>Status:</strong> <span style="background: ${statusColor[data.status]}; color: white; padding: 5px 10px; border-radius: 20px; font-weight: bold;">${data.status}</span>
                    </div>
                    <div style="margin: 20px 0;">
                        <strong>Order Date:</strong> ${new Date(data.order_date).toLocaleDateString()}
                    </div>
                    <div style="margin: 20px 0;">
                        <strong>Total Amount:</strong> ₹${data.total_amount}
                    </div>
                    
                    <h4 style="margin-top: 30px;">Items:</h4>
                    <ul style="list-style: none; padding: 0;">
                        ${data.items.map(item => `
                            <li style="padding: 10px; background: white; margin: 5px 0; border-radius: 4px;">
                                ${item.medicine} × ${item.quantity} - ₹${item.price}
                            </li>
                        `).join('')}
                    </ul>
                    
                    <h4 style="margin-top: 30px;">Delivery Information:</h4>
                    <div style="background: white; padding: 15px; border-radius: 4px;">
                        <p><strong>Tracking Number:</strong> ${data.delivery.tracking_number}</p>
                        <p><strong>Status:</strong> ${data.delivery.status}</p>
                        <p><strong>Current Location:</strong> ${data.delivery.current_location}</p>
                        <p><strong>Estimated Delivery:</strong> ${data.delivery.estimated_delivery ? new Date(data.delivery.estimated_delivery).toLocaleDateString() : 'TBD'}</p>
                        ${data.delivery.actual_delivery ? `<p><strong>Delivered On:</strong> ${new Date(data.delivery.actual_delivery).toLocaleDateString()}</p>` : ''}
                    </div>
                </div>
            `;
        })
        .catch(error => {
            console.error('Error:', error);
            document.getElementById('trackingInfo').innerHTML = '<p style="color: #dc3545; padding: 20px; text-align: center;">Order not found. Please check the order ID.</p>';
        });
}

// Show notification
function showNotification(message) {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #28a745;
        color: white;
        padding: 15px 25px;
        border-radius: 8px;
        z-index: 2000;
        animation: slideIn 0.3s ease;
    `;
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Initialize on page load
window.addEventListener('load', () => {
    updateCartDisplay();
    displayMedicinesForOrder();
});
