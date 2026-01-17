// Store cart data in localStorage
let cartItems = JSON.parse(localStorage.getItem('cart')) || [];

// Search medicines
function searchMedicines() {
    const query = document.getElementById('searchInput').value;
    
    if (!query.trim()) {
        location.reload();
        return;
    }

    fetch(`/api/medicines/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById('medicinesGrid');
            grid.innerHTML = '';
            
            if (data.medicines.length === 0) {
                grid.innerHTML = '<div class="no-medicines" style="grid-column: 1/-1;"><p>No medicines found matching your search.</p></div>';
                return;
            }
            
            data.medicines.forEach(medicine => {
                grid.innerHTML += createMedicineCard(medicine);
            });
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Error searching medicines');
        });
}

// Filter medicines
function filterMedicines() {
    const category = document.getElementById('categoryFilter').value;
    const stock = document.getElementById('stockFilter').value;
    
    const cards = document.querySelectorAll('.medicine-card');
    let visibleCount = 0;
    
    cards.forEach(card => {
        let show = true;
        
        if (category) {
            const cardCategory = card.querySelector('.category').textContent;
            show = show && cardCategory.includes(category);
        }
        
        if (stock) {
            const stockStatus = card.querySelector('.stock-status').classList.contains('in-stock') ? 'in-stock' : 'out-of-stock';
            show = show && stockStatus === stock;
        }
        
        card.style.display = show ? '' : 'none';
        if (show) visibleCount++;
    });
    
    if (visibleCount === 0) {
        document.getElementById('medicinesGrid').innerHTML = '<div class="no-medicines" style="grid-column: 1/-1;"><p>No medicines match your filters.</p></div>';
    }
}

// View medicine details
function viewMedicineDetails(medicineId) {
    fetch(`/api/medicines/${medicineId}/`)
        .then(response => response.json())
        .then(data => {
            const modalBody = document.getElementById('modalBody');
            const rxBadge = data.prescription_required ? '<span class="prescription-badge">Prescription Required</span>' : '';
            
            modalBody.innerHTML = `
                <h2>${data.name}</h2>
                <p style="color: #666; margin: 10px 0;">Category: <strong>${data.category}</strong></p>
                <p style="color: #666; margin: 10px 0;">Dosage: <strong>${data.dosage}</strong></p>
                <p style="color: #666; margin: 10px 0;">Manufacturer: <strong>${data.manufacturer}</strong></p>
                <p style="margin: 10px 0;">${data.description}</p>
                <div style="margin: 20px 0; padding: 15px; background: #f8f9fa; border-radius: 8px;">
                    <h3 style="margin: 0 0 10px 0;">Price: <span style="color: #007bff;">₹${data.price}</span></h3>
                    <p style="margin: 0; color: #666;">Stock Available: <strong>${data.in_stock ? data.stock + ' units' : 'Out of Stock'}</strong></p>
                </div>
                <div style="margin: 20px 0;">
                    ${rxBadge}
                </div>
                <button class="btn btn-primary" onclick="addToCart(${data.id}, '${data.name}')" style="width: 100%; margin-top: 10px;" 
                        ${!data.in_stock ? 'disabled' : ''}>
                    <i class="fas fa-shopping-cart"></i> Add to Cart
                </button>
            `;
            
            document.getElementById('medicineModal').classList.add('active');
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Error loading medicine details');
        });
}

// Close medicine modal
function closeMedicineModal() {
    document.getElementById('medicineModal').classList.remove('active');
}

// Add to cart
function addToCart(medicineId, medicineName) {
    const existingItem = cartItems.find(item => item.id === medicineId);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cartItems.push({
            id: medicineId,
            name: medicineName,
            quantity: 1
        });
    }
    
    localStorage.setItem('cart', JSON.stringify(cartItems));
    closeMedicineModal();
    
    // Show notification
    showNotification(`${medicineName} added to cart!`);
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

// Create medicine card HTML
function createMedicineCard(medicine) {
    const inStock = medicine.in_stock ? 'In Stock' : 'Out of Stock';
    const stockClass = medicine.in_stock ? 'in-stock' : 'out-of-stock';
    const rxBadge = medicine.prescription_required ? '<span class="prescription-badge">Rx Required</span>' : '';
    
    return `
        <div class="medicine-card">
            <div class="medicine-image">
                <i class="fas fa-tablet"></i>
            </div>
            <div class="medicine-info">
                <h4>${medicine.name}</h4>
                <p class="category">${medicine.category}</p>
                <p class="description">${medicine.description.substring(0, 50)}...</p>
                <div class="dosage">
                    <small>${medicine.dosage}</small>
                </div>
                <div class="stock-info">
                    <span class="stock-status ${stockClass}">${inStock} (${medicine.stock})</span>
                </div>
                ${rxBadge}
            </div>
            <div class="medicine-price">
                <span class="price">₹${medicine.price}</span>
            </div>
            <div class="medicine-actions">
                <button class="btn btn-small" onclick="viewMedicineDetails(${medicine.id})">
                    <i class="fas fa-eye"></i> View
                </button>
                <button class="btn btn-small btn-primary" onclick="addToCart(${medicine.id}, '${medicine.name}')" 
                        ${!medicine.in_stock ? 'disabled' : ''}>
                    <i class="fas fa-shopping-cart"></i> Add
                </button>
            </div>
        </div>
    `;
}

// Scroll to section
function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

// Close modal on outside click
window.onclick = function(event) {
    const modal = document.getElementById('medicineModal');
    if (event.target === modal) {
        modal.classList.remove('active');
    }
}
