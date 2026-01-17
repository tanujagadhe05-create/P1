// Switch between tabs
function switchTab(tabName) {
    const contents = document.querySelectorAll('.tab-content');
    const buttons = document.querySelectorAll('.tab-btn');
    
    contents.forEach(content => content.classList.remove('active'));
    buttons.forEach(button => button.classList.remove('active'));
    
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
    
    // Load tab-specific data
    if (tabName === 'delivery') {
        loadDeliveryTracking();
    } else if (tabName === 'alerts') {
        loadAlertsAndRefills();
    }
}

// Open stock update modal
function openStockModal(medicineId, medicineName, currentStock) {
    document.getElementById('medicineId').value = medicineId;
    document.getElementById('medicineName').value = medicineName;
    document.getElementById('currentStock').value = currentStock;
    document.getElementById('newStock').value = currentStock;
    document.getElementById('minStockLevel').value = 10;
    
    document.getElementById('stockModal').classList.add('active');
}

// Close stock modal
function closeStockModal() {
    document.getElementById('stockModal').classList.remove('active');
}

// Update stock
function updateStock(event) {
    event.preventDefault();
    
    const medicineId = document.getElementById('medicineId').value;
    const newStock = document.getElementById('newStock').value;
    const minStockLevel = document.getElementById('minStockLevel').value;
    
    const data = {
        medicine_id: parseInt(medicineId),
        stock: parseInt(newStock),
        min_stock_level: parseInt(minStockLevel)
    };
    
    fetch('/api/stock/update/', {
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
            showNotification('Stock updated successfully!');
            closeStockModal();
            setTimeout(() => {
                location.reload();
            }, 1000);
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Error updating stock');
    });
}

// Open order status modal
function openOrderModal(orderId) {
    document.getElementById('orderId').value = orderId;
    document.getElementById('orderModal').classList.add('active');
}

// Close order modal
function closeOrderModal() {
    document.getElementById('orderModal').classList.remove('active');
}

// Update order status
function updateOrderStatus(event) {
    event.preventDefault();
    
    const orderId = document.getElementById('orderId').value;
    const status = document.getElementById('orderStatus').value;
    
    const data = {
        order_id: parseInt(orderId),
        status: status
    };
    
    fetch('/api/orders/update-status/', {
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
            showNotification('Order status updated!');
            closeOrderModal();
            setTimeout(() => {
                location.reload();
            }, 1000);
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Error updating order');
    });
}

// Load delivery tracking information
function loadDeliveryTracking() {
    const deliveryDiv = document.getElementById('deliveryTrackingList');
    deliveryDiv.innerHTML = '<p style="text-align: center;">Loading delivery data...</p>';
    
    // This would typically fetch delivery data via API
    // For demo purposes, showing placeholder
    deliveryDiv.innerHTML = `
        <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
            <h3>Active Deliveries</h3>
            <div style="margin-top: 20px;">
                <div class="delivery-timeline">
                    <div class="timeline-item">
                        <div class="timeline-marker completed">
                            <i class="fas fa-check"></i>
                        </div>
                        <div class="timeline-content">
                            <h4>Order Confirmed</h4>
                            <p>Order has been confirmed and ready for packing</p>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-marker completed">
                            <i class="fas fa-box"></i>
                        </div>
                        <div class="timeline-content">
                            <h4>Packed</h4>
                            <p>Medicines have been packed and ready for dispatch</p>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-marker">
                            <i class="fas fa-truck"></i>
                        </div>
                        <div class="timeline-content">
                            <h4>Out for Delivery</h4>
                            <p>Currently in transit to customer address</p>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-marker">
                            <i class="fas fa-check-circle"></i>
                        </div>
                        <div class="timeline-content">
                            <h4>Delivered</h4>
                            <p>Pending delivery completion</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

// Load alerts and refill requests
function loadAlertsAndRefills() {
    const alertsDiv = document.getElementById('refillRequestsList');
    alertsDiv.innerHTML = '<p style="text-align: center;">Loading refill requests...</p>';
    
    fetch('/api/refills/pending/')
        .then(response => response.json())
        .then(data => {
            alertsDiv.innerHTML = '';
            
            if (data.refill_requests.length === 0) {
                alertsDiv.innerHTML = '<p style="padding: 20px; text-align: center; color: #999;">No pending refill requests</p>';
                return;
            }
            
            data.refill_requests.forEach(refill => {
                alertsDiv.innerHTML += `
                    <div class="refill-request">
                        <div style="display: grid; grid-template-columns: 2fr 1fr 1fr auto; gap: 15px; align-items: center;">
                            <div>
                                <strong>Refill ID: #${refill.id}</strong>
                                <p style="margin: 5px 0; color: #666;">Customer: ${refill.customer}</p>
                                <p style="margin: 5px 0; color: #666;">Medicine: ${refill.medicine}</p>
                                <p style="margin: 5px 0; color: #999; font-size: 12px;">Date: ${new Date(refill.date).toLocaleDateString()}</p>
                            </div>
                            <div style="text-align: center;">
                                <strong style="font-size: 18px;">${refill.quantity}</strong>
                                <p style="color: #666; font-size: 12px;">Units</p>
                            </div>
                            <div>
                                <button class="btn btn-approve" onclick="approveRefill(${refill.id})" style="width: 100%; margin-bottom: 5px;">
                                    <i class="fas fa-check"></i> Approve
                                </button>
                                <button class="btn btn-reject" onclick="rejectRefill(${refill.id})" style="width: 100%;">
                                    <i class="fas fa-times"></i> Reject
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });
        })
        .catch(error => {
            console.error('Error:', error);
            alertsDiv.innerHTML = '<p style="color: #dc3545; padding: 20px; text-align: center;">Error loading refill requests</p>';
        });
    
    // Load low stock alerts
    loadLowStockAlerts();
}

// Load low stock alerts
function loadLowStockAlerts() {
    fetch('/api/alerts/low-stock/')
        .then(response => response.json())
        .then(data => {
            if (data.low_stock_medicines.length > 0) {
                const alertsHTML = data.low_stock_medicines.map(medicine => `
                    <div class="low-stock ${medicine.shortage >= 5 ? 'critical' : ''}">
                        <div>
                            <strong>${medicine.name}</strong>
                            <p style="margin: 5px 0; color: inherit; font-size: 14px;">Current: ${medicine.current_stock} | Minimum: ${medicine.min_level}</p>
                        </div>
                        <div>Shortage: <strong>${medicine.shortage}</strong></div>
                        <div>Priority: <strong>${medicine.shortage >= 5 ? 'URGENT' : 'NORMAL'}</strong></div>
                        <button class="btn btn-small" onclick="openStockModal(${medicine.id}, '${medicine.name}', ${medicine.current_stock})" style="margin: 0;">
                            <i class="fas fa-edit"></i> Update
                        </button>
                    </div>
                `).join('');
                
                const alertsDiv = document.getElementById('refillRequestsList');
                const h3 = alertsDiv.querySelector('h3') || document.createElement('h3');
                if (!alertsDiv.querySelector('h3')) {
                    h3.textContent = 'Low Stock Alerts';
                    h3.style.marginTop = '30px';
                    h3.style.marginBottom = '15px';
                    alertsDiv.appendChild(h3);
                }
                
                const container = document.createElement('div');
                container.innerHTML = alertsHTML;
                alertsDiv.appendChild(container);
            }
        })
        .catch(error => console.error('Error loading low stock alerts:', error));
}

// Approve refill
function approveRefill(refillId) {
    if (confirm('Approve this refill request?')) {
        showNotification('Refill approved! Creating order...');
        // In a real system, this would create an order and update refill status
        setTimeout(() => {
            loadAlertsAndRefills();
        }, 500);
    }
}

// Reject refill
function rejectRefill(refillId) {
    if (confirm('Reject this refill request?')) {
        showNotification('Refill rejected');
        // In a real system, this would update refill status
        setTimeout(() => {
            loadAlertsAndRefills();
        }, 500);
    }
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

// Close modals on outside click
window.onclick = function(event) {
    const stockModal = document.getElementById('stockModal');
    const orderModal = document.getElementById('orderModal');
    
    if (event.target === stockModal) {
        stockModal.classList.remove('active');
    }
    if (event.target === orderModal) {
        orderModal.classList.remove('active');
    }
}

// Initialize
window.addEventListener('load', () => {
    loadAlertsAndRefills();
});
