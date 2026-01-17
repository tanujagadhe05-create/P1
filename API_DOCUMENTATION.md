# 🔌 API Documentation & Usage Guide

## Table of Contents
1. [Overview](#overview)
2. [Medicine APIs](#medicine-apis)
3. [Order APIs](#order-apis)
4. [Pharmacy APIs](#pharmacy-apis)
5. [Refill APIs](#refill-apis)
6. [Admin/Pharmacist APIs](#admin-pharmacist-apis)
7. [Error Codes](#error-codes)
8. [Authentication](#authentication)

---

## Overview

### Base URL
```
http://localhost:8000
```

### API Response Format
All API responses follow standard JSON format:

#### Success Response
```json
{
    "success": true,
    "data": { /* response data */ },
    "message": "Operation completed successfully"
}
```

#### Error Response
```json
{
    "error": "Error message",
    "error_code": "ERROR_CODE",
    "status": 400
}
```

### Authentication
Most endpoints require user authentication via session. Pass `customer_id` in session for customer endpoints.

---

## Medicine APIs

### 1. Search Medicines
Search for medicines by name, description, category, or manufacturer.

**Endpoint:** `GET /api/medicines/search/`

**Parameters:**
```
q (optional):        Search query string
category (optional): Filter by category
```

**Example Request:**
```bash
curl "http://localhost:8000/api/medicines/search/?q=aspirin&category=Pain%20Relief"
```

**Example Response:**
```json
{
    "medicines": [
        {
            "id": 1,
            "name": "Aspirin 500mg Tablet",
            "price": 199,
            "stock": 150,
            "category": "Pain Relief",
            "description": "Effective pain relief and fever reducer",
            "dosage": "500mg",
            "strength": "500mg",
            "form": "Tablet",
            "manufacturer": "Bayer Healthcare",
            "prescription_required": false,
            "in_stock": true,
            "rating": 4.8,
            "availability_status": "Available"
        }
    ],
    "count": 1
}
```

---

### 2. Get Medicine Details
Get comprehensive information about a specific medicine.

**Endpoint:** `GET /api/medicines/<medicine_id>/`

**Parameters:**
```
medicine_id: ID of the medicine (required)
```

**Example Request:**
```bash
curl "http://localhost:8000/api/medicines/1/"
```

**Example Response:**
```json
{
    "id": 1,
    "name": "Aspirin 500mg Tablet",
    "price": 199,
    "stock": 150,
    "category": "Pain Relief",
    "description": "Effective pain relief and fever reducer",
    "detailed_info": "Aspirin is a non-steroidal anti-inflammatory drug...",
    "dosage": "500mg",
    "strength": "500mg",
    "form": "Tablet",
    "manufacturer": "Bayer Healthcare",
    "country_origin": "India",
    "batch_number": "BN-2024-789456",
    "expiry_date": "2026-03-15",
    "manufactured_date": "2024-03-15",
    "active_ingredients": "Acetylsalicylic Acid",
    "inactive_ingredients": "Cellulose, Magnesium Stearate",
    "uses": "Pain relief, fever reduction, anti-inflammatory",
    "side_effects": "Stomach upset, heartburn, rare severe bleeding",
    "contraindications": "Avoid if allergic to aspirin or NSAIDs",
    "interactions": "May interact with blood thinners, other NSAIDs",
    "storage_instructions": "Store in cool, dry place away from moisture",
    "dosage_instructions": "Take 1-2 tablets every 4-6 hours",
    "fda_approved": true,
    "license_number": "DL-2024-00123",
    "regulatory_approval_date": "2024-01-01",
    "prescription_required": false,
    "in_stock": true,
    "is_expired": false,
    "is_low_stock": false,
    "availability_status": "Available",
    "rating": 4.8,
    "total_reviews": 2450,
    "reviews": [
        {
            "id": 1,
            "customer": "John Doe",
            "rating": 5,
            "title": "Works great for headaches",
            "review_text": "This medicine works quickly and effectively...",
            "verified_purchase": true,
            "date": "2024-12-20T10:30:00Z"
        }
    ]
}
```

---

### 3. Get Medicine Categories
Get all available medicine categories.

**Endpoint:** `GET /api/medicines/categories/`

**Example Request:**
```bash
curl "http://localhost:8000/api/medicines/categories/"
```

**Example Response:**
```json
{
    "categories": [
        {"value": "Antibiotics", "label": "Antibiotics"},
        {"value": "Pain Relief", "label": "Pain Relief"},
        {"value": "Cold & Cough", "label": "Cold & Cough"},
        {"value": "Vitamins", "label": "Vitamins"},
        {"value": "Digestive", "label": "Digestive"},
        {"value": "Skin Care", "label": "Skin Care"},
        {"value": "Heart & Blood", "label": "Heart & Blood"}
    ]
}
```

---

### 4. Add Medicine Review
Submit a review for a medicine.

**Endpoint:** `POST /api/medicines/<medicine_id>/review/`

**Required Fields:**
```json
{
    "medicine_id": 1,
    "rating": 5,
    "title": "Excellent product",
    "review_text": "This medicine works very well..."
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/medicines/1/review/" \
  -H "Content-Type: application/json" \
  -d '{
    "medicine_id": 1,
    "rating": 5,
    "title": "Excellent product",
    "review_text": "This medicine works very well for pain relief."
  }'
```

**Example Response:**
```json
{
    "success": true,
    "message": "Review added successfully",
    "review_id": 1
}
```

---

## Order APIs

### 1. Create Order
Create a new order with multiple medicines.

**Endpoint:** `POST /api/orders/create/`

**Required Fields:**
```json
{
    "delivery_address": "123 Main St, City",
    "items": [
        {
            "medicine_id": 1,
            "quantity": 2
        },
        {
            "medicine_id": 3,
            "quantity": 1
        }
    ],
    "notes": "Please deliver in morning"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/orders/create/" \
  -H "Content-Type: application/json" \
  -d '{
    "delivery_address": "123 Main Street, Mumbai, 400001",
    "items": [
        {"medicine_id": 1, "quantity": 2},
        {"medicine_id": 3, "quantity": 1}
    ],
    "notes": "Please deliver before 2 PM"
  }'
```

**Example Response:**
```json
{
    "success": true,
    "order_id": 15,
    "tracking_number": "PHAB12CD34EF",
    "total_amount": 597
}
```

---

### 2. Get Order Status
Retrieve detailed order and delivery status.

**Endpoint:** `GET /api/orders/<order_id>/status/`

**Parameters:**
```
order_id: ID of the order (required)
```

**Example Request:**
```bash
curl "http://localhost:8000/api/orders/15/status/"
```

**Example Response:**
```json
{
    "order_id": 15,
    "status": "In Transit",
    "order_date": "2025-01-18T10:30:00Z",
    "total_amount": 597,
    "delivery_address": "123 Main Street, Mumbai, 400001",
    "items": [
        {
            "medicine": "Aspirin 500mg",
            "quantity": 2,
            "price": 199
        },
        {
            "medicine": "Paracetamol 500mg",
            "quantity": 1,
            "price": 89
        }
    ],
    "delivery": {
        "tracking_number": "PHAB12CD34EF",
        "status": "Out for Delivery",
        "current_location": "Local Delivery Center",
        "estimated_delivery": "2025-01-19T18:00:00Z",
        "actual_delivery": null
    }
}
```

---

## Pharmacy APIs

### 1. Get Pharmacy Details
Get comprehensive pharmacy information including services, hours, and certifications.

**Endpoint:** `GET /api/pharmacy/details/`

**Example Request:**
```bash
curl "http://localhost:8000/api/pharmacy/details/"
```

**Example Response:**
```json
{
    "name": "Digital Pharmacy",
    "registration_number": "PHARM-REG-2015-00123",
    "license_number": "DPL-MUMBAI-00456",
    "email": "support@digitalpharmacy.com",
    "phone": "+91 9876543210",
    "phone_alternate": "+91 9876543211",
    "website": "https://digitalpharmacy.com",
    "address": {
        "street": "123 Medical Plaza, Health Street",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400001",
        "country": "India"
    },
    "owner": {
        "name": "Dr. Rajesh Sharma",
        "phone": "+91 9876543200"
    },
    "pharmacist": {
        "name": "Ms. Priya Patel",
        "license": "PHR-2010"
    },
    "services": {
        "home_delivery": true,
        "cash_on_delivery": true,
        "online_payment": true,
        "prescription_verification": true,
        "generic_substitution": false
    },
    "hours": {
        "opening": "09:00:00",
        "closing": "21:00:00",
        "is_24_hours": false,
        "sunday_open": true
    },
    "certifications": {
        "gmp_certified": true,
        "iso_certified": "ISO 9001:2015",
        "fda_registered": true,
        "whitelisted": true
    },
    "is_open_now": true,
    "license_valid": true
}
```

---

## Refill APIs

### 1. Create Refill Request
Request a refill for a previously purchased medicine.

**Endpoint:** `POST /api/refills/create/`

**Required Fields:**
```json
{
    "medicine_id": 1,
    "quantity": 2
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/refills/create/" \
  -H "Content-Type: application/json" \
  -d '{
    "medicine_id": 1,
    "quantity": 2
  }'
```

**Example Response:**
```json
{
    "success": true,
    "refill_id": 8,
    "message": "Refill request submitted successfully"
}
```

---

## Admin/Pharmacist APIs

### 1. Update Medicine Stock
Update stock levels for a medicine.

**Endpoint:** `POST /api/stock/update/`

**Required Fields:**
```json
{
    "medicine_id": 1,
    "stock": 200,
    "min_stock_level": 20
}
```

**Requires:** Pharmacist/Admin role

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/stock/update/" \
  -H "Content-Type: application/json" \
  -d '{
    "medicine_id": 1,
    "stock": 200,
    "min_stock_level": 20
  }'
```

**Example Response:**
```json
{
    "success": true,
    "message": "Stock updated"
}
```

---

### 2. Update Order Status
Update the status of an order.

**Endpoint:** `POST /api/orders/update-status/`

**Status Options:**
- Pending
- Confirmed
- Packed
- In Transit
- Delivered
- Cancelled

**Required Fields:**
```json
{
    "order_id": 15,
    "status": "Packed"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/orders/update-status/" \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 15,
    "status": "Packed"
  }'
```

**Example Response:**
```json
{
    "success": true,
    "message": "Order status updated"
}
```

---

### 3. Update Delivery Status
Update delivery tracking information.

**Endpoint:** `POST /api/delivery/update-status/`

**Status Options:**
- Pending
- Out for Delivery
- Delivered
- Failed

**Required Fields:**
```json
{
    "delivery_id": 1,
    "status": "Out for Delivery",
    "location": "Local Delivery Center"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/delivery/update-status/" \
  -H "Content-Type: application/json" \
  -d '{
    "delivery_id": 1,
    "status": "Out for Delivery",
    "location": "Local Delivery Center"
  }'
```

**Example Response:**
```json
{
    "success": true,
    "message": "Delivery status updated"
}
```

---

### 4. Get Low Stock Alerts
Get all medicines with low stock.

**Endpoint:** `GET /api/alerts/low-stock/`

**Example Request:**
```bash
curl "http://localhost:8000/api/alerts/low-stock/"
```

**Example Response:**
```json
{
    "low_stock_medicines": [
        {
            "id": 5,
            "name": "Vitamin D3 1000IU",
            "current_stock": 5,
            "min_level": 20,
            "shortage": 15
        },
        {
            "id": 7,
            "name": "Cough Syrup 100ml",
            "current_stock": 8,
            "min_level": 25,
            "shortage": 17
        }
    ]
}
```

---

### 5. Get Pending Refill Requests
Get all pending refill requests.

**Endpoint:** `GET /api/refills/pending/`

**Example Request:**
```bash
curl "http://localhost:8000/api/refills/pending/"
```

**Example Response:**
```json
{
    "refill_requests": [
        {
            "id": 1,
            "customer": "John Doe",
            "medicine": "Aspirin 500mg",
            "quantity": 2,
            "date": "2025-01-18T10:30:00Z"
        },
        {
            "id": 2,
            "customer": "Jane Smith",
            "medicine": "Paracetamol 500mg",
            "quantity": 1,
            "date": "2025-01-17T15:45:00Z"
        }
    ]
}
```

---

## Error Codes

### HTTP Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid parameters or missing required fields |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 409 | Conflict | Duplicate entry or conflict |
| 500 | Server Error | Internal server error |

### Error Response Examples

**Invalid Parameters:**
```json
{
    "error": "Insufficient stock for Aspirin",
    "status": 400
}
```

**Not Authenticated:**
```json
{
    "error": "Customer not authenticated",
    "status": 401
}
```

**Resource Not Found:**
```json
{
    "error": "Medicine with ID 999 not found",
    "status": 404
}
```

---

## Authentication

### Session-Based Authentication

Most endpoints use session-based authentication. The customer ID is stored in the session:

```python
# Login/Create Customer
customer = Customer.objects.create(
    name="John Doe",
    email="john@example.com",
    phone="9876543210",
    address="123 Main St",
    city="Mumbai",
    pincode="400001"
)
request.session['customer_id'] = customer.id
```

### CSRF Protection

All POST/PUT/DELETE requests require CSRF token:

```html
<form method="POST">
    {% csrf_token %}
    <!-- form fields -->
</form>
```

Or in AJAX:

```javascript
fetch('/api/orders/create/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify({
        delivery_address: "123 Main St",
        items: [{medicine_id: 1, quantity: 2}]
    })
});
```

### Rate Limiting

API endpoints are rate-limited to prevent abuse:

- **Search:** 100 requests per hour per IP
- **Create Order:** 10 requests per minute per user
- **General APIs:** 1000 requests per hour per IP

---

## Testing with cURL

### Test Search Medicines
```bash
curl "http://localhost:8000/api/medicines/search/?q=aspirin"
```

### Test Get Medicine Details
```bash
curl "http://localhost:8000/api/medicines/1/"
```

### Test Get Pharmacy Details
```bash
curl "http://localhost:8000/api/pharmacy/details/"
```

### Test Create Order (with authentication)
```bash
curl -X POST "http://localhost:8000/api/orders/create/" \
  -H "Content-Type: application/json" \
  -b "sessionid=your_session_id" \
  -d '{
    "delivery_address": "123 Main St",
    "items": [{"medicine_id": 1, "quantity": 2}]
  }'
```

---

## Integration Examples

### JavaScript/Fetch API

```javascript
// Search medicines
async function searchMedicines(query) {
    const response = await fetch(
        `/api/medicines/search/?q=${encodeURIComponent(query)}`
    );
    return await response.json();
}

// Get medicine details
async function getMedicineDetails(medicineId) {
    const response = await fetch(`/api/medicines/${medicineId}/`);
    return await response.json();
}

// Create order
async function createOrder(items, address) {
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    const response = await fetch('/api/orders/create/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken,
        },
        body: JSON.stringify({
            items: items,
            delivery_address: address,
        })
    });
    return await response.json();
}

// Get order status
async function getOrderStatus(orderId) {
    const response = await fetch(`/api/orders/${orderId}/status/`);
    return await response.json();
}
```

### Python Requests

```python
import requests
import json

BASE_URL = "http://localhost:8000"

# Search medicines
response = requests.get(
    f"{BASE_URL}/api/medicines/search/",
    params={"q": "aspirin"}
)
medicines = response.json()

# Get medicine details
response = requests.get(f"{BASE_URL}/api/medicines/1/")
medicine = response.json()

# Get pharmacy details
response = requests.get(f"{BASE_URL}/api/pharmacy/details/")
pharmacy = response.json()

# Create order (requires authentication)
session = requests.Session()
response = session.post(
    f"{BASE_URL}/api/orders/create/",
    json={
        "items": [{"medicine_id": 1, "quantity": 2}],
        "delivery_address": "123 Main St"
    }
)
order = response.json()
```

---

**API Documentation Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** Django REST API
