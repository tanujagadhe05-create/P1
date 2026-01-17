# Digital Pharmacy System

A comprehensive, user-friendly autonomous digital pharmacy platform built with Django, HTML, CSS, and JavaScript. This system streamlines medicine management, customer ordering, and delivery tracking.

## 🎯 Features

### For Customers
- **Medicine Search & Browsing**
  - Search medicines by name, category, or dosage
  - Filter by category and stock availability
  - View detailed medicine information
  - Check real-time stock status

- **Easy Ordering**
  - Add medicines to cart
  - Upload prescriptions for Rx-required medicines
  - Track order status in real-time
  - View delivery progress with timeline
  - Save delivery addresses

- **Medicine Refills**
  - Request automatic refills for regular medicines
  - Track refill status
  - Quick reorder of previous medicines

- **Order Tracking**
  - Real-time delivery status updates
  - View order history
  - Download receipts
  - Cancel/modify orders

### For Pharmacists
- **Inventory Management**
  - Monitor medicine stock levels
  - Set minimum stock thresholds
  - Update stock quantities
  - View low-stock alerts
  - Track medicine expiry dates

- **Order Management**
  - View all customer orders
  - Update order status (Pending → Confirmed → Packed → In Transit → Delivered)
  - View order details and items
  - Cancel orders if needed

- **Delivery Tracking**
  - Real-time delivery status updates
  - Track current delivery location
  - Assign delivery partners
  - Update delivery timelines

- **Refill Requests**
  - Approve/reject refill requests
  - Convert refills to orders
  - Monitor refill patterns

- **Alerts & Notifications**
  - Low stock alerts
  - Pending order notifications
  - Delivery completion reminders
  - Critical stock warnings

## 🏗️ System Architecture

### Database Models
- **Medicine**: Stores medicine details, pricing, and stock
- **Customer**: Customer profile and address information
- **Order**: Customer orders with status tracking
- **OrderItem**: Line items in orders
- **Delivery**: Delivery tracking information
- **Refill**: Customer refill requests
- **InventoryAlert**: Low stock alerts

### Frontend Components
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern UI**: Beautiful gradient backgrounds, smooth animations
- **Interactive Forms**: Real-time validation and feedback
- **Dynamic Modals**: For medicine details and order management

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 6.0+
- SQLite (included with Django)

### Installation

1. **Clone/Setup the Project**
   ```bash
   cd c:\Users\DELL\Documents\EY_4.0_AVCOE\Pro1\P1
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv env
   env\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install django
   ```

4. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create Superuser (Optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access the Application**
   - Homepage: http://localhost:8000/
   - Customer Dashboard: http://localhost:8000/customer-dashboard/
   - Pharmacist Dashboard: http://localhost:8000/pharmacist-dashboard/
   - Admin: http://localhost:8000/admin/

## 📁 Project Structure

```
pharmacy/
├── migrations/              # Database migrations
├── static/
│   ├── style.css           # Responsive & attractive CSS
│   ├── main.js             # Homepage & search functionality
│   ├── customer.js         # Customer dashboard features
│   └── pharmacist.js       # Pharmacist dashboard features
├── templates/pharmacy/
│   ├── index.html          # Homepage
│   ├── customer_dashboard.html
│   └── pharmacist_dashboard.html
├── models.py               # Database models
├── views.py                # API endpoints & views
├── urls.py                 # URL routing
└── admin.py                # Admin configuration

pharmacy_project/
├── settings.py             # Django settings
├── urls.py                 # Project URLs
├── wsgi.py                 # WSGI config
└── asgi.py                 # ASGI config
```

## 🎨 UI/UX Highlights

### Responsive Design
- **Desktop**: Full-width layout with multi-column grids
- **Tablet**: Optimized grid layout with adjusted spacing
- **Mobile**: Single-column layout with touch-friendly buttons

### Visual Effects
- Smooth fade-in animations on page load
- Hover effects with scale and color transitions
- Pulse animations on interactive elements
- Bounce animations on navigation icons
- Smooth transitions on all interactions

### Color Scheme
- **Primary**: #007bff (Blue)
- **Secondary**: #6c63ff (Purple)
- **Success**: #28a745 (Green)
- **Danger**: #dc3545 (Red)
- **Warning**: #ffc107 (Yellow)

## 🔧 API Endpoints

### Medicine APIs
- `GET /api/medicines/search/?q=query` - Search medicines
- `GET /api/medicines/<id>/` - Get medicine details

### Order APIs
- `POST /api/orders/create/` - Create new order
- `GET /api/orders/<id>/status/` - Get order status

### Refill APIs
- `POST /api/refills/create/` - Request refill
- `GET /api/refills/pending/` - Get pending refills

### Pharmacist APIs
- `POST /api/stock/update/` - Update medicine stock
- `POST /api/orders/update-status/` - Update order status
- `POST /api/delivery/update-status/` - Update delivery status
- `GET /api/alerts/low-stock/` - Get low stock alerts

## 💡 Usage Examples

### Customer Workflow
1. Browse medicines on homepage
2. Search for specific medicines
3. View medicine details
4. Add to cart
5. Proceed to checkout
6. Enter delivery address
7. Confirm order
8. Track delivery status

### Pharmacist Workflow
1. View dashboard with statistics
2. Check inventory status
3. Approve pending orders
4. Update order processing status
5. Monitor deliveries
6. Approve refill requests
7. Update stock levels for low inventory

## 🔐 Security Features

- CSRF protection on all forms
- Session-based customer authentication
- Input validation on all forms
- SQL injection prevention via Django ORM
- Secure password handling (admin)

## 📱 Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🎓 Learning Resources

### For Customization
- Modify colors in CSS `:root` variables
- Add new fields to models and create migrations
- Create additional views and endpoints
- Extend JavaScript with more features

### Adding New Features
1. Define database model in `models.py`
2. Create migration: `python manage.py makemigrations`
3. Apply migration: `python manage.py migrate`
4. Add view/API endpoint in `views.py`
5. Add URL route in `urls.py`
6. Create/update HTML templates
7. Add JavaScript functionality

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Issues
```bash
python manage.py flush  # Clear all data
python manage.py migrate  # Re-apply migrations
```

### Static Files Not Loading
- Ensure `STATICFILES_DIRS` path exists
- Run `python manage.py collectstatic`

## 📝 Data Samples

### Sample Medicine Data
```python
Medicine.objects.create(
    name="Aspirin",
    category="Pain Relief",
    price=50.0,
    stock=100,
    dosage="500mg",
    manufacturer="Generic Pharma",
    min_stock_level=10,
    prescription_required=False
)
```

### Sample Order Creation
```python
customer = Customer.objects.create(
    name="John Doe",
    email="john@example.com",
    phone="9876543210",
    address="123 Main St",
    city="Mumbai",
    pincode="400001"
)

order = Order.objects.create(
    customer=customer,
    delivery_address="123 Main St, Mumbai",
    status="Pending"
)
```

## 🚀 Future Enhancements

- Payment gateway integration
- Email notifications
- SMS alerts
- Mobile app
- Advanced analytics
- AI-based recommendations
- Prescription upload and validation
- Loyalty program
- Subscription plans
- Multi-language support

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Consult Django documentation: https://docs.djangoproject.com/

## 📄 License

This project is provided as-is for educational and development purposes.

---

**Version**: 1.0.0  
**Last Updated**: January 2026  
**Platform**: Django 6.0, Python 3.8+
