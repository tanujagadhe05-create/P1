from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from django.db import models
from datetime import timedelta
import json
import uuid

from .models import Medicine, Customer, Order, OrderItem, Delivery, InventoryAlert, Refill, Pharmacy, MedicineReview, Prescription

# ================== CUSTOMER VIEWS ==================

def index(request):
    medicines = Medicine.objects.all()
    low_stock_medicines = Medicine.objects.filter(stock__lte=models.F('min_stock_level'))
    context = {
        'medicines': medicines,
        'low_stock_count': low_stock_medicines.count()
    }
    return render(request, 'pharmacy/index.html', context)

def pharmacy_details(request):
    """Detailed pharmacy information page"""
    try:
        pharmacy = Pharmacy.objects.first()
    except:
        pharmacy = None
    
    context = {
        'pharmacy': pharmacy
    }
    return render(request, 'pharmacy/pharmacy_details.html', context)

def medicine_detail(request, medicine_id):
    """Detailed medicine information page"""
    medicine = get_object_or_404(Medicine, id=medicine_id)
    reviews = medicine.reviews.all()[:5]
    
    context = {
        'medicine': medicine,
        'reviews': reviews,
        'avg_rating': medicine.rating,
    }
    return render(request, 'pharmacy/medicine_detail.html', context)

def customer_dashboard(request):
    if request.method == 'POST':
        # Create or update customer
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')
        
        customer, created = Customer.objects.update_or_create(
            email=email,
            defaults={
                'name': name,
                'phone': phone,
                'address': address,
                'city': city,
                'pincode': pincode,
            }
        )
        request.session['customer_id'] = customer.id
        return redirect('customer_dashboard')
    
    customer_id = request.session.get('customer_id')
    customer = None
    orders = []
    
    if customer_id:
        customer = get_object_or_404(Customer, id=customer_id)
        orders = Order.objects.filter(customer=customer)
    
    medicines = Medicine.objects.all()
    return render(request, 'pharmacy/customer_dashboard.html', {
        'customer': customer,
        'orders': orders,
        'medicines': medicines
    })

def pharmacist_dashboard(request):
    medicines = Medicine.objects.all()
    orders = Order.objects.all()
    low_stock = Medicine.objects.filter(stock__lte=models.F('min_stock_level'))
    
    return render(request, 'pharmacy/pharmacist_dashboard.html', {
        'medicines': medicines,
        'orders': orders,
        'low_stock': low_stock,
        'total_medicines': medicines.count(),
        'total_orders': orders.count(),
    })

# ================== MEDICINE API ==================

@csrf_exempt
@require_http_methods(["GET"])
def search_medicines(request):
    """Search medicines by name, category, or description"""
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    
    medicines = Medicine.objects.all()
    
    if query:
        medicines = medicines.filter(
            models.Q(name__icontains=query) |
            models.Q(description__icontains=query) |
            models.Q(category__icontains=query) |
            models.Q(manufacturer__icontains=query)
        )
    
    if category:
        medicines = medicines.filter(category=category)
    
    data = [{
        'id': m.id,
        'name': m.name,
        'price': m.price,
        'stock': m.stock,
        'category': m.category,
        'description': m.description,
        'dosage': m.dosage,
        'strength': m.strength,
        'form': m.form,
        'manufacturer': m.manufacturer,
        'prescription_required': m.prescription_required,
        'in_stock': m.stock > 0,
        'rating': m.rating,
        'availability_status': m.get_availability_status(),
    } for m in medicines]
    
    return JsonResponse({'medicines': data, 'count': len(data)})

@csrf_exempt
@require_http_methods(["GET"])
def get_medicine_details(request, medicine_id):
    """Get comprehensive medicine details"""
    medicine = get_object_or_404(Medicine, id=medicine_id)
    reviews = medicine.reviews.all()
    
    data = {
        'id': medicine.id,
        'name': medicine.name,
        'price': medicine.price,
        'stock': medicine.stock,
        'category': medicine.category,
        'description': medicine.description,
        'detailed_info': medicine.detailed_info,
        'dosage': medicine.dosage,
        'strength': medicine.strength,
        'form': medicine.form,
        'manufacturer': medicine.manufacturer,
        'country_origin': medicine.country_origin,
        'batch_number': medicine.batch_number,
        'expiry_date': medicine.expiry_date.isoformat() if medicine.expiry_date else None,
        'manufactured_date': medicine.manufactured_date.isoformat() if medicine.manufactured_date else None,
        
        # Medical Information
        'active_ingredients': medicine.active_ingredients,
        'inactive_ingredients': medicine.inactive_ingredients,
        'uses': medicine.uses,
        'side_effects': medicine.side_effects,
        'contraindications': medicine.contraindications,
        'interactions': medicine.interactions,
        'storage_instructions': medicine.storage_instructions,
        'dosage_instructions': medicine.dosage_instructions,
        
        # Regulatory
        'fda_approved': medicine.fda_approved,
        'license_number': medicine.license_number,
        'regulatory_approval_date': medicine.regulatory_approval_date.isoformat() if medicine.regulatory_approval_date else None,
        
        # Status
        'prescription_required': medicine.prescription_required,
        'in_stock': medicine.stock > 0,
        'is_expired': medicine.is_expired(),
        'is_low_stock': medicine.is_low_stock(),
        'availability_status': medicine.get_availability_status(),
        
        # Ratings
        'rating': medicine.rating,
        'total_reviews': medicine.total_reviews,
        'reviews': [{
            'id': r.id,
            'customer': r.customer.name,
            'rating': r.rating,
            'title': r.title,
            'review_text': r.review_text,
            'verified_purchase': r.verified_purchase,
            'date': r.created_at.isoformat(),
        } for r in reviews],
    }
    
    return JsonResponse(data)

@csrf_exempt
@require_http_methods(["GET"])
def get_medicine_categories(request):
    """Get all medicine categories"""
    categories = Medicine.CATEGORY_CHOICES
    data = [{'value': cat[0], 'label': cat[1]} for cat in categories]
    return JsonResponse({'categories': data})

@csrf_exempt
@require_http_methods(["POST"])
def add_medicine_review(request):
    """Add review for a medicine"""
    try:
        data = json.loads(request.body)
        customer_id = request.session.get('customer_id')
        
        if not customer_id:
            return JsonResponse({'error': 'Customer not authenticated'}, status=400)
        
        customer = get_object_or_404(Customer, id=customer_id)
        medicine = get_object_or_404(Medicine, id=data['medicine_id'])
        
        review, created = MedicineReview.objects.update_or_create(
            medicine=medicine,
            customer=customer,
            defaults={
                'rating': data['rating'],
                'title': data.get('title', ''),
                'review_text': data.get('review_text', ''),
                'verified_purchase': True,
            }
        )
        
        # Update medicine average rating
        avg_rating = medicine.reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
        medicine.rating = avg_rating
        medicine.total_reviews = medicine.reviews.count()
        medicine.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Review added successfully',
            'review_id': review.id
        })
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

# ================== PHARMACY API ==================

@csrf_exempt
@require_http_methods(["GET"])
def get_pharmacy_details(request):
    """Get pharmacy information"""
    try:
        pharmacy = Pharmacy.objects.first()
        if not pharmacy:
            return JsonResponse({'error': 'Pharmacy details not found'}, status=404)
        
        data = {
            'name': pharmacy.name,
            'registration_number': pharmacy.registration_number,
            'license_number': pharmacy.license_number,
            'email': pharmacy.email,
            'phone': pharmacy.phone,
            'phone_alternate': pharmacy.phone_alternate,
            'website': pharmacy.website,
            'address': {
                'street': pharmacy.street_address,
                'city': pharmacy.city,
                'state': pharmacy.state,
                'pincode': pharmacy.pincode,
                'country': pharmacy.country,
            },
            'owner': {
                'name': pharmacy.owner_name,
                'phone': pharmacy.owner_phone,
            },
            'pharmacist': {
                'name': pharmacy.pharmacist_name,
                'license': pharmacy.pharmacist_license,
            },
            'services': {
                'home_delivery': pharmacy.home_delivery,
                'cash_on_delivery': pharmacy.cash_on_delivery,
                'online_payment': pharmacy.online_payment,
                'prescription_verification': pharmacy.prescription_verification,
                'generic_substitution': pharmacy.generic_substitution,
            },
            'hours': {
                'opening': pharmacy.opening_time.isoformat(),
                'closing': pharmacy.closing_time.isoformat(),
                'is_24_hours': pharmacy.is_open_24_hours,
                'sunday_open': pharmacy.sunday_open,
            },
            'certifications': {
                'gmp_certified': pharmacy.gmp_certified,
                'iso_certified': pharmacy.iso_certified,
                'fda_registered': pharmacy.fda_registered,
                'whitelisted': pharmacy.whitelisted,
            },
            'is_open_now': pharmacy.is_open_now(),
            'license_valid': pharmacy.is_license_valid(),
        }
        
        return JsonResponse(data)
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

# ================== ORDER MANAGEMENT ==================

@csrf_exempt
@require_http_methods(["POST"])
def create_order(request):
    try:
        data = json.loads(request.body)
        
        customer_id = request.session.get('customer_id')
        if not customer_id:
            return JsonResponse({'error': 'Customer not authenticated'}, status=400)
        
        customer = get_object_or_404(Customer, id=customer_id)
        
        # Create order
        order = Order.objects.create(
            customer=customer,
            delivery_address=data.get('delivery_address', customer.address),
            notes=data.get('notes', '')
        )
        
        total_amount = 0
        items = data.get('items', [])
        
        for item in items:
            medicine = get_object_or_404(Medicine, id=item['medicine_id'])
            quantity = int(item['quantity'])
            
            if medicine.stock < quantity:
                order.delete()
                return JsonResponse({'error': f'Insufficient stock for {medicine.name}'}, status=400)
            
            medicine.stock -= quantity
            medicine.save()
            
            price = medicine.price * quantity
            total_amount += price
            
            OrderItem.objects.create(
                order=order,
                medicine=medicine,
                quantity=quantity,
                price_at_purchase=medicine.price
            )
        
        order.total_amount = total_amount
        order.save()
        
        # Create delivery tracking
        tracking_number = f"PH{uuid.uuid4().hex[:10].upper()}"
        Delivery.objects.create(
            order=order,
            tracking_number=tracking_number,
            estimated_delivery=timezone.now() + timedelta(days=2)
        )
        
        return JsonResponse({
            'success': True,
            'order_id': order.id,
            'tracking_number': tracking_number,
            'total_amount': total_amount
        })
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_order_status(request, order_id):
    """Get detailed order and delivery status"""
    order = get_object_or_404(Order, id=order_id)
    delivery = order.delivery
    
    data = {
        'order_id': order.id,
        'status': order.status,
        'order_date': order.order_date.isoformat(),
        'total_amount': order.total_amount,
        'delivery_address': order.delivery_address,
        'items': [{
            'medicine': item.medicine.name,
            'quantity': item.quantity,
            'price': item.price_at_purchase
        } for item in order.items.all()],
        'delivery': {
            'tracking_number': delivery.tracking_number,
            'status': delivery.status,
            'current_location': delivery.current_location,
            'estimated_delivery': delivery.estimated_delivery.isoformat() if delivery.estimated_delivery else None,
            'actual_delivery': delivery.actual_delivery.isoformat() if delivery.actual_delivery else None,
        } if delivery else None,
    }
    
    return JsonResponse(data)

# ================== REFILL MANAGEMENT ==================

@csrf_exempt
@require_http_methods(["POST"])
def create_refill(request):
    """Create refill request for a medicine"""
    try:
        data = json.loads(request.body)
        customer_id = request.session.get('customer_id')
        
        if not customer_id:
            return JsonResponse({'error': 'Customer not authenticated'}, status=400)
        
        customer = get_object_or_404(Customer, id=customer_id)
        medicine = get_object_or_404(Medicine, id=data['medicine_id'])
        
        refill = Refill.objects.create(
            customer=customer,
            medicine=medicine,
            quantity=data['quantity']
        )
        
        return JsonResponse({
            'success': True,
            'refill_id': refill.id,
            'message': 'Refill request submitted successfully'
        })
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

# ================== PHARMACIST MANAGEMENT ==================

@csrf_exempt
@require_http_methods(["POST"])
def update_medicine_stock(request):
    """Update medicine stock"""
    try:
        data = json.loads(request.body)
        medicine = get_object_or_404(Medicine, id=data['medicine_id'])
        
        medicine.stock = data['stock']
        medicine.min_stock_level = data.get('min_stock_level', medicine.min_stock_level)
        medicine.save()
        
        return JsonResponse({'success': True, 'message': 'Stock updated'})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["POST"])
def update_order_status(request):
    """Update order status"""
    try:
        data = json.loads(request.body)
        order = get_object_or_404(Order, id=data['order_id'])
        
        order.status = data['status']
        order.save()
        
        # Update delivery status
        if order.delivery:
            if data['status'] == 'Packed':
                order.delivery.status = 'Out for Delivery'
            elif data['status'] == 'Delivered':
                order.delivery.status = 'Delivered'
                order.delivery.actual_delivery = timezone.now()
            
            order.delivery.save()
        
        return JsonResponse({'success': True, 'message': 'Order status updated'})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["POST"])
def update_delivery_status(request):
    """Update delivery status"""
    try:
        data = json.loads(request.body)
        delivery = get_object_or_404(Delivery, id=data['delivery_id'])
        
        delivery.status = data['status']
        delivery.current_location = data.get('location', delivery.current_location)
        
        if data['status'] == 'Delivered':
            delivery.actual_delivery = timezone.now()
            delivery.order.status = 'Delivered'
            delivery.order.save()
        
        delivery.save()
        
        return JsonResponse({'success': True, 'message': 'Delivery status updated'})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_low_stock_alerts(request):
    """Get all low stock medicines"""
    medicines = Medicine.objects.filter(stock__lte=models.F('min_stock_level'))
    
    data = [{
        'id': m.id,
        'name': m.name,
        'current_stock': m.stock,
        'min_level': m.min_stock_level,
        'shortage': m.min_stock_level - m.stock
    } for m in medicines]
    
    return JsonResponse({'low_stock_medicines': data})

@csrf_exempt
@require_http_methods(["GET"])
def get_refill_requests(request):
    """Get all pending refill requests"""
    refills = Refill.objects.filter(status='Pending')
    
    data = [{
        'id': r.id,
        'customer': r.customer.name,
        'medicine': r.medicine.name,
        'quantity': r.quantity,
        'date': r.refill_date.isoformat()
    } for r in refills]
    
    return JsonResponse({'refill_requests': data})
