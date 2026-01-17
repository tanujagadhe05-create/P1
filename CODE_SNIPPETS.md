# Code Snippets & Examples - Digital Pharmacy System

## 🔍 API Usage Examples

### 1. Search Medicines

**JavaScript:**
```javascript
function searchMedicines() {
    const query = document.getElementById('searchInput').value;
    
    fetch(`/api/medicines/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            console.log('Found medicines:', data.medicines);
            // Process results...
        });
}
```

**Response:**
```json
{
    "medicines": [
        {
            "id": 1,
            "name": "Paracetamol",
            "price": 50.0,
            "stock": 500,
            "category": "Pain Relief",
            "description": "For pain and fever",
            "dosage": "500mg",
            "prescription_required": false,
            "in_stock": true
        }
    ]
}
```

---

### 2. Create Order

**JavaScript:**
```javascript
function createOrder(items, deliveryAddress, notes) {
    const data = {
        items: items.map(item => ({
            medicine_id: item.id,
            quantity: item.quantity
        })),
        delivery_address: deliveryAddress,
        notes: notes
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
            console.log('Order ID:', data.order_id);
            console.log('Tracking:', data.tracking_number);
            console.log('Total:', data.total_amount);
        }
    });
}
```

**Response:**
```json
{
    "success": true,
    "order_id": 1,
    "tracking_number": "PH34A5B6C7D8",
    "total_amount": 450.50
}
```

---

### 3. Get Order Status

**JavaScript:**
```javascript
function getOrderStatus(orderId) {
    fetch(`/api/orders/${orderId}/status/`)
        .then(response => response.json())
        .then(data => {
            console.log('Order Status:', data.status);
            console.log('Delivery Location:', data.delivery.current_location);
            console.log('ETA:', data.delivery.estimated_delivery);
        });
}
```

**Response:**
```json
{
    "order_id": 1,
    "status": "In Transit",
    "order_date": "2026-01-18T10:30:00Z",
    "total_amount": 450.50,
    "items": [
        {
            "medicine": "Paracetamol",
            "quantity": 2,
            "price": 50.0
        }
    ],
    "delivery": {
        "tracking_number": "PH34A5B6C7D8",
        "status": "Out for Delivery",
        "current_location": "Downtown Hub",
        "estimated_delivery": "2026-01-18T16:00:00Z",
        "actual_delivery": null
    }
}
```

---

## 🛠️ Database Model Examples

### Create Medicine
```python
from pharmacy.models import Medicine

# Create a new medicine
medicine = Medicine.objects.create(
    name="Aspirin",
    description="Pain reliever and anti-inflammatory",
    price=45.0,
    stock=200,
    min_stock_level=20,
    prescription_required=False,
    category="Pain Relief",
    dosage="500mg",
    manufacturer="Generic Pharma",
)

# Or update existing
medicine = Medicine.objects.get(id=1)
medicine.stock = 250
medicine.save()
```

### Create Customer & Order
```python
from pharmacy.models import Customer, Order, OrderItem, Delivery
import uuid
from datetime import timedelta
from django.utils import timezone

# Create customer
customer = Customer.objects.create(
    name="John Doe",
    email="john@example.com",
    phone="9876543210",
    address="123 Main Street",
    city="Mumbai",
    pincode="400001"
)

# Create order
order = Order.objects.create(
    customer=customer,
    delivery_address=customer.address,
    status="Pending",
    notes="Please deliver in evening"
)

# Add items to order
medicine = Medicine.objects.get(id=1)
OrderItem.objects.create(
    order=order,
    medicine=medicine,
    quantity=2,
    price_at_purchase=medicine.price
)

# Create delivery tracking
tracking_number = f"PH{uuid.uuid4().hex[:10].upper()}"
Delivery.objects.create(
    order=order,
    tracking_number=tracking_number,
    status="Pending",
    estimated_delivery=timezone.now() + timedelta(days=2)
)
```

### Query Orders
```python
from pharmacy.models import Order

# Get customer orders
customer = Customer.objects.get(id=1)
orders = Order.objects.filter(customer=customer)

# Get pending orders
pending_orders = Order.objects.filter(status='Pending')

# Get delivered orders
delivered = Order.objects.filter(status='Delivered')

# Get orders with items
orders_with_items = Order.objects.prefetch_related('items')

# Order details
for order in orders:
    print(f"Order #{order.id}: {order.status}")
    for item in order.items.all():
        print(f"  - {item.medicine.name} × {item.quantity}")
    print(f"  Total: ₹{order.total_amount}")
```

---

## 📱 JavaScript DOM Manipulation

### Update UI with Data
```javascript
// Display medicine cards
function displayMedicines(medicines) {
    const container = document.getElementById('medicineList');
    container.innerHTML = medicines.map(medicine => `
        <div class="medicine-card">
            <h3>${medicine.name}</h3>
            <p class="price">₹${medicine.price}</p>
            <p class="stock">Stock: ${medicine.stock}</p>
            <button onclick="addToCart(${medicine.id})">Add to Cart</button>
        </div>
    `).join('');
}

// Update cart display
function updateCart(items) {
    const cartCount = document.getElementById('cartCount');
    const cartTotal = document.getElementById('cartTotal');
    
    let total = 0;
    items.forEach(item => {
        total += item.price * item.quantity;
    });
    
    cartCount.textContent = items.length;
    cartTotal.textContent = total.toFixed(2);
}

// Show notification
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: ${type === 'success' ? '#28a745' : '#dc3545'};
        color: white;
        border-radius: 8px;
        z-index: 9999;
    `;
    
    document.body.appendChild(notification);
    setTimeout(() => notification.remove(), 3000);
}
```

---

## 🎨 CSS Examples

### Responsive Grid
```css
.medicines-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 20px;
    max-width: 1400px;
    margin: 0 auto;
}

@media (max-width: 768px) {
    .medicines-grid {
        grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
        gap: 15px;
    }
}

@media (max-width: 480px) {
    .medicines-grid {
        grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
        gap: 10px;
    }
}
```

### Hover Animation
```css
.medicine-card {
    transition: all 0.3s ease;
    box-shadow: 0 4px 8px rgba(0,0,0,0.12);
}

.medicine-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 8px 16px rgba(0,0,0,0.15);
    border: 1px solid #007bff;
}
```

### Gradient Background
```css
.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 100px 20px;
}
```

### Animations
```css
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.medicine-card {
    animation: fadeIn 0.6s ease backwards;
}
```

---

## 🔐 CSRF Protection

### Get CSRF Token
```javascript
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

// Use in fetch
const token = getCookie('csrftoken');
const headers = {
    'Content-Type': 'application/json',
    'X-CSRFToken': token
};
```

---

## 📊 Data Validation

### Form Validation
```javascript
function validateOrderForm(data) {
    const errors = [];
    
    if (!data.customer_name || data.customer_name.trim().length < 2) {
        errors.push('Customer name must be at least 2 characters');
    }
    
    if (!data.email || !data.email.includes('@')) {
        errors.push('Valid email is required');
    }
    
    if (!data.phone || data.phone.length < 10) {
        errors.push('Valid phone number is required');
    }
    
    if (!data.address || data.address.trim().length < 5) {
        errors.push('Valid address is required');
    }
    
    if (!data.items || data.items.length === 0) {
        errors.push('At least one item is required');
    }
    
    return {
        isValid: errors.length === 0,
        errors: errors
    };
}
```

---

## 🔧 Django Settings

### Required Settings (settings.py)
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pharmacy'  # Your app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

# Static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'pharmacy' / 'static',
]

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

---

## 📝 Common Tasks

### Add New Field to Medicine Model
```python
# 1. Edit models.py
class Medicine(models.Model):
    # ... existing fields ...
    new_field = models.CharField(max_length=100, default='')

# 2. Create migration
# python manage.py makemigrations

# 3. Apply migration
# python manage.py migrate

# 4. Update templates to display new field
# In index.html: {{ medicine.new_field }}
```

### Filter Low Stock Items
```python
# In views.py
from django.db.models import F

low_stock = Medicine.objects.filter(stock__lte=F('min_stock_level'))

# Or in template
{% for medicine in medicines %}
    {% if medicine.is_low_stock %}
        <span class="alert">Low Stock!</span>
    {% endif %}
{% endfor %}
```

### Get Today's Orders
```python
from django.utils import timezone
from datetime import date

today_orders = Order.objects.filter(
    order_date__date=date.today()
)
```

---

## 🧪 Testing Examples

### Test API Endpoint
```bash
# Search medicines
curl "http://localhost:8000/api/medicines/search/?q=paracetamol"

# Get medicine details
curl "http://localhost:8000/api/medicines/1/"

# Create order (requires POST)
curl -X POST "http://localhost:8000/api/orders/create/" \
    -H "Content-Type: application/json" \
    -d '{"items": [{"medicine_id": 1, "quantity": 2}], "delivery_address": "123 Main St"}'
```

### Test with Python
```python
import requests

# Search medicines
response = requests.get('http://localhost:8000/api/medicines/search/?q=test')
print(response.json())

# Get medicine
response = requests.get('http://localhost:8000/api/medicines/1/')
print(response.json())
```

---

## 🚀 Performance Tips

### Optimize Queries
```python
# Bad: N+1 query problem
for order in Order.objects.all():
    print(order.customer.name)  # Query per order

# Good: Use select_related
for order in Order.objects.select_related('customer'):
    print(order.customer.name)

# Good: Use prefetch_related
for order in Order.objects.prefetch_related('items'):
    for item in order.items.all():
        print(item.medicine.name)
```

### Cache Results
```javascript
// Cache fetch results
let medicineCache = {};

async function getMedicineWithCache(id) {
    if (medicineCache[id]) {
        return medicineCache[id];
    }
    
    const response = await fetch(`/api/medicines/${id}/`);
    const data = await response.json();
    medicineCache[id] = data;
    return data;
}
```

---

## 📚 Useful Links

- **Django Documentation**: https://docs.djangoproject.com/
- **MDN Web Docs**: https://developer.mozilla.org/
- **CSS Tricks**: https://css-tricks.com/
- **Can I Use**: https://caniuse.com/

---

**Happy Coding! 🎉**
