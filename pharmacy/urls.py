from django.urls import path
from . import views

urlpatterns = [
    # Main Pages
    path('', views.index, name='index'),
    path('customer-dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('pharmacist-dashboard/', views.pharmacist_dashboard, name='pharmacist_dashboard'),
    path('pharmacy-details/', views.pharmacy_details, name='pharmacy_details'),
    path('medicine/<int:medicine_id>/', views.medicine_detail, name='medicine_detail'),
    
    # Medicine APIs
    path('api/medicines/search/', views.search_medicines, name='search_medicines'),
    path('api/medicines/<int:medicine_id>/', views.get_medicine_details, name='get_medicine_details'),
    path('api/medicines/categories/', views.get_medicine_categories, name='get_medicine_categories'),
    path('api/medicines/<int:medicine_id>/review/', views.add_medicine_review, name='add_medicine_review'),
    
    # Pharmacy APIs
    path('api/pharmacy/details/', views.get_pharmacy_details, name='get_pharmacy_details'),
    
    # Order Management
    path('api/orders/create/', views.create_order, name='create_order'),
    path('api/orders/<int:order_id>/status/', views.get_order_status, name='get_order_status'),
    
    # Refill Management
    path('api/refills/create/', views.create_refill, name='create_refill'),
    
    # Pharmacist APIs
    path('api/stock/update/', views.update_medicine_stock, name='update_medicine_stock'),
    path('api/orders/update-status/', views.update_order_status, name='update_order_status'),
    path('api/delivery/update-status/', views.update_delivery_status, name='update_delivery_status'),
    path('api/alerts/low-stock/', views.get_low_stock_alerts, name='get_low_stock_alerts'),
    path('api/refills/pending/', views.get_refill_requests, name='get_refill_requests'),
]
