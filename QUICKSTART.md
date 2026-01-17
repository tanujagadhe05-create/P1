# Quick Start Guide - Digital Pharmacy System

## ⚡ 5-Minute Setup

### Step 1: Open Command Prompt
Navigate to your project folder:
```bash
cd c:\Users\DELL\Documents\EY_4.0_AVCOE\Pro1\P1
```

### Step 2: Activate Virtual Environment
```bash
env\Scripts\activate
```

### Step 3: Start the Server
```bash
python manage.py runserver
```

### Step 4: Open in Browser
Visit: **http://localhost:8000/**

---

## 🎯 Testing the Application

### Homepage Features
✅ **Browse Medicines** - View all available medicines
✅ **Search** - Search by name or category
✅ **Filter** - Filter by category and stock status
✅ **View Details** - Click on medicine cards for details
✅ **Quick Links** - Navigate to customer/pharmacist dashboards

### Customer Dashboard (http://localhost:8000/customer-dashboard/)

1. **Profile Tab**
   - Enter your name, email, phone
   - Add delivery address
   - Click "Save Profile"

2. **Search Medicines Tab**
   - Search for medicines
   - Add to cart with quantity
   - View total amount
   - Checkout

3. **Orders Tab**
   - View your order history
   - Check order status
   - See items in each order

4. **Refills Tab**
   - Search medicines to refill
   - Request refills
   - Track refill status

5. **Tracking Tab**
   - Enter order ID
   - View real-time delivery status
   - See current location and ETA

### Pharmacist Dashboard (http://localhost:8000/pharmacist-dashboard/)

1. **Inventory Tab**
   - View all medicines
   - See stock levels
   - Click "Edit" to update stock
   - Monitor low stock items

2. **Orders Tab**
   - View all customer orders
   - Update order status
   - Track order progress

3. **Delivery Tab**
   - Real-time tracking
   - See delivery timeline
   - Update delivery status

4. **Alerts & Refills Tab**
   - View low stock alerts
   - See refill requests
   - Approve/reject requests

---

## 🧪 Sample Data to Test

### Add Sample Medicines
Open Django shell:
```bash
python manage.py shell
```

Run this code:
```python
from pharmacy.models import Medicine

medicines = [
    {
        'name': 'Paracetamol',
        'category': 'Pain Relief',
        'price': 50.0,
        'stock': 500,
        'dosage': '500mg',
        'manufacturer': 'Generic Pharma',
        'min_stock_level': 10
    },
    {
        'name': 'Amoxicillin',
        'category': 'Antibiotic',
        'price': 150.0,
        'stock': 200,
        'dosage': '250mg',
        'manufacturer': 'Generic Pharma',
        'min_stock_level': 15,
        'prescription_required': True
    },
    {
        'name': 'Cough Syrup',
        'category': 'Cold & Flu',
        'price': 100.0,
        'stock': 100,
        'dosage': '100ml',
        'manufacturer': 'Generic Pharma',
        'min_stock_level': 10
    },
    {
        'name': 'Vitamin C',
        'category': 'Vitamins',
        'price': 75.0,
        'stock': 300,
        'dosage': '1000mg',
        'manufacturer': 'Generic Pharma',
        'min_stock_level': 20
    }
]

for medicine in medicines:
    Medicine.objects.create(**medicine)

print("Sample medicines created successfully!")
exit()
```

---

## 🎨 Customization

### Change Colors
Edit `pharmacy/static/style.css`:
```css
:root {
    --primary-color: #007bff;      /* Blue - Change this */
    --secondary-color: #6c63ff;    /* Purple - Change this */
    --success-color: #28a745;      /* Green */
    --danger-color: #dc3545;       /* Red */
}
```

### Add New Pages
1. Create HTML file in `pharmacy/templates/pharmacy/`
2. Add view in `pharmacy/views.py`
3. Add URL in `pharmacy/urls.py`
4. Link it in navigation

### Modify Database
1. Edit model in `pharmacy/models.py`
2. Run: `python manage.py makemigrations`
3. Run: `python manage.py migrate`

---

## 🐛 Common Issues & Solutions

### Issue: Port 8000 already in use
**Solution**: Use different port
```bash
python manage.py runserver 8001
```

### Issue: Static files not loading
**Solution**: Ensure `static` folder exists in pharmacy app
```bash
# Create if missing
mkdir pharmacy\static
```

### Issue: Database errors
**Solution**: Reset database
```bash
python manage.py migrate zero pharmacy
python manage.py migrate
```

### Issue: Module not found
**Solution**: Activate virtual environment
```bash
env\Scripts\activate
pip install -r requirements.txt
```

---

## 📊 File Descriptions

| File | Purpose |
|------|---------|
| `models.py` | Database structure (Medicine, Customer, Order, etc.) |
| `views.py` | Business logic and API endpoints |
| `urls.py` | URL routing |
| `style.css` | Responsive and attractive styling |
| `main.js` | Homepage functionality |
| `customer.js` | Customer dashboard features |
| `pharmacist.js` | Pharmacist dashboard features |
| `index.html` | Homepage |
| `customer_dashboard.html` | Customer interface |
| `pharmacist_dashboard.html` | Pharmacist interface |

---

## ✨ Key Features Explanation

### 1. Medicine Search
- Uses Django ORM to query database
- Filters by name, description, and category
- Returns results in JSON format

### 2. Shopping Cart
- Stores items in browser localStorage
- Persists across page refreshes
- Calculates totals automatically

### 3. Order Management
- Tracks order status through pipeline
- Updates inventory when order placed
- Generates unique tracking numbers

### 4. Delivery Tracking
- Shows timeline of order progress
- Displays current location
- Updates ETA in real-time

### 5. Inventory Alerts
- Monitors stock levels
- Triggers alerts when below minimum
- Highlights critical items

---

## 🎓 Learning Tips

1. **Start with Homepage**: Understand the layout and navigation
2. **Test Customer Flow**: Create a profile → Search → Order
3. **Explore Admin Panel**: Visit http://localhost:8000/admin/
4. **Check Browser Console**: View errors and API responses (F12)
5. **Read Code Comments**: Understand the logic flow
6. **Modify CSS**: Practice responsive design
7. **Add Features**: Create new views and templates

---

## 📱 Responsive Design Breakpoints

| Device | Width | Layout |
|--------|-------|--------|
| Desktop | 1024px+ | Multi-column grids |
| Tablet | 768px-1023px | 2-column layout |
| Mobile | <768px | Single-column stacking |
| Small Mobile | <480px | Optimized for small screens |

---

## 🔗 Useful Commands

```bash
# Activate environment
env\Scripts\activate

# Deactivate environment
deactivate

# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Access Django shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Check for issues
python manage.py check
```

---

## 🎉 You're Ready!

Your Digital Pharmacy System is now ready to use. Start exploring:

1. **Homepage**: Browse and search medicines
2. **Customer Dashboard**: Create profile and place orders
3. **Pharmacist Dashboard**: Manage inventory and orders

Enjoy! 🚀
