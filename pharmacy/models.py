from django.db import models
from django.utils import timezone

class Medicine(models.Model):
    CATEGORY_CHOICES = [
        ('Antibiotics', 'Antibiotics'),
        ('Pain Relief', 'Pain Relief'),
        ('Cold & Cough', 'Cold & Cough'),
        ('Vitamins', 'Vitamins'),
        ('Digestive', 'Digestive'),
        ('Skin Care', 'Skin Care'),
        ('Eye Care', 'Eye Care'),
        ('Ear Care', 'Ear Care'),
        ('Heart & Blood', 'Heart & Blood'),
        ('Diabetes', 'Diabetes'),
        ('General', 'General'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(default='')
    detailed_info = models.TextField(default="No info yet")
    price = models.FloatField()
    stock = models.IntegerField()
    min_stock_level = models.IntegerField(default=10)
    prescription_required = models.BooleanField(default=False)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='General')
    dosage = models.CharField(max_length=100, default='')
    strength = models.CharField(max_length=100, default='', help_text='e.g., 500mg, 1%')
    form = models.CharField(max_length=50, default='Tablet', help_text='e.g., Tablet, Capsule, Liquid, Injection')
    manufacturer = models.CharField(max_length=100, default='')
    country_origin = models.CharField(max_length=50, default='India')
    batch_number = models.CharField(max_length=50, default='')
    manufactured_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    
    # Medical Details
    active_ingredients = models.TextField(default='', help_text='Comma-separated list of active ingredients')
    inactive_ingredients = models.TextField(default='', help_text='Comma-separated list of inactive ingredients')
    uses = models.TextField(default='', help_text='Medical uses and indications')
    side_effects = models.TextField(default='', help_text='Possible side effects')
    contraindications = models.TextField(default='', help_text='When NOT to use this medicine')
    interactions = models.TextField(default='', help_text='Drug interactions and warnings')
    storage_instructions = models.TextField(default='Store in cool, dry place')
    dosage_instructions = models.TextField(default='Follow doctor\'s prescription')
    
    # Regulatory & Safety
    fda_approved = models.BooleanField(default=False)
    license_number = models.CharField(max_length=50, default='')
    regulatory_approval_date = models.DateField(null=True, blank=True)
    
    # Rating & Reviews
    rating = models.FloatField(default=0.0, help_text='Average rating 0-5')
    total_reviews = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Medicine'
        verbose_name_plural = 'Medicines'

    def __str__(self):
        return f"{self.name} - {self.strength}"

    def is_low_stock(self):
        return self.stock <= self.min_stock_level
    
    def is_expired(self):
        from django.utils import timezone
        if self.expiry_date:
            return self.expiry_date <= timezone.now().date()
        return False
    
    def get_availability_status(self):
        if self.is_expired():
            return 'Expired'
        elif self.stock == 0:
            return 'Out of Stock'
        elif self.is_low_stock():
            return 'Low Stock'
        else:
            return 'Available'

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Packed', 'Packed'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders', null=True, blank=True)
    order_date = models.DateTimeField(auto_now_add=True, null=True)
    total_amount = models.FloatField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    prescription_file = models.FileField(upload_to='prescriptions/', blank=True, null=True)
    delivery_address = models.TextField(default='')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        ordering = ['-order_date']

    def __str__(self):
        return f"Order #{self.id} - {self.customer.name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price_at_purchase = models.FloatField()
    
    def __str__(self):
        return f"{self.medicine.name} x {self.quantity}"

class Delivery(models.Model):
    DELIVERY_STATUS = [
        ('Pending', 'Pending'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
        ('Failed', 'Failed'),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='delivery')
    delivery_partner = models.CharField(max_length=100, default='In-house Delivery')
    status = models.CharField(max_length=20, choices=DELIVERY_STATUS, default='Pending')
    estimated_delivery = models.DateTimeField(null=True, blank=True)
    actual_delivery = models.DateTimeField(null=True, blank=True)
    current_location = models.CharField(max_length=200, default='Pharmacy')
    tracking_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Delivery for Order #{self.order.id}"

class InventoryAlert(models.Model):
    medicine = models.OneToOneField(Medicine, on_delete=models.CASCADE, related_name='alert')
    alert_triggered = models.BooleanField(default=False)
    last_alerted = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Alert for {self.medicine.name}"

class Refill(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='refills')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    refill_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"Refill - {self.customer.name} - {self.medicine.name}"

class Pharmacy(models.Model):
    """Pharmacy Details and Information"""
    name = models.CharField(max_length=200, default='Digital Pharmacy')
    registration_number = models.CharField(max_length=50, unique=True)
    license_number = models.CharField(max_length=50, unique=True)
    license_expiry = models.DateField()
    
    # Contact Information
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    phone_alternate = models.CharField(max_length=15, blank=True)
    website = models.URLField(blank=True)
    
    # Address
    street_address = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    country = models.CharField(max_length=50, default='India')
    coordinates = models.CharField(max_length=100, blank=True, help_text='Latitude, Longitude')
    
    # Business Details
    owner_name = models.CharField(max_length=100)
    owner_phone = models.CharField(max_length=15)
    pharmacist_name = models.CharField(max_length=100)
    pharmacist_license = models.CharField(max_length=50)
    established_year = models.IntegerField()
    
    # Certifications & Compliance
    gmp_certified = models.BooleanField(default=True)
    iso_certified = models.CharField(max_length=50, blank=True, help_text='e.g., ISO 9001:2015')
    fda_registered = models.BooleanField(default=True)
    whitelisted = models.BooleanField(default=True)
    
    # Operating Hours
    opening_time = models.TimeField(default='09:00')
    closing_time = models.TimeField(default='21:00')
    is_open_24_hours = models.BooleanField(default=False)
    sunday_open = models.BooleanField(default=True)
    
    # Services
    home_delivery = models.BooleanField(default=True)
    cash_on_delivery = models.BooleanField(default=True)
    online_payment = models.BooleanField(default=True)
    prescription_verification = models.BooleanField(default=True)
    generic_substitution = models.BooleanField(default=False)
    
    # Pharmacy Description & Info
    about = models.TextField(blank=True, help_text='About the pharmacy')
    mission = models.TextField(blank=True, help_text='Mission statement')
    specialization = models.TextField(blank=True, help_text='Specialized medicines or services')
    
    # Safety & Compliance Info
    data_privacy_policy = models.TextField(blank=True)
    terms_conditions = models.TextField(blank=True)
    return_policy = models.TextField(blank=True)
    security_certifications = models.CharField(max_length=200, blank=True, help_text='e.g., SSL, PCI-DSS')
    
    # Contact Info
    support_email = models.EmailField(blank=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Pharmacy Details'
        verbose_name_plural = 'Pharmacy Details'
    
    def __str__(self):
        return self.name
    
    def is_license_valid(self):
        from django.utils import timezone
        return self.license_expiry > timezone.now().date()
    
    def is_open_now(self):
        from django.utils import timezone
        from datetime import datetime
        
        if self.is_open_24_hours:
            return True
        
        current_time = timezone.now().time()
        today = timezone.now().weekday()
        
        if today == 6 and not self.sunday_open:  # Sunday
            return False
        
        return self.opening_time <= current_time <= self.closing_time

class MedicineReview(models.Model):
    """Customer Reviews for Medicines"""
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='reviews')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # 1-5 stars
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    verified_purchase = models.BooleanField(default=True)
    helpful_count = models.IntegerField(default=0)
    unhelpful_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ('medicine', 'customer')
    
    def __str__(self):
        return f"{self.customer.name} - {self.medicine.name} ({self.rating}★)"

class Prescription(models.Model):
    """Digital Prescription Storage"""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='prescriptions')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    doctor_name = models.CharField(max_length=100)
    doctor_registration = models.CharField(max_length=50)
    hospital_clinic = models.CharField(max_length=100)
    prescription_date = models.DateField()
    valid_until = models.DateField()
    quantity_prescribed = models.IntegerField()
    dosage_per_intake = models.CharField(max_length=100)
    frequency = models.CharField(max_length=100, help_text='e.g., Once daily, Twice daily')
    duration = models.CharField(max_length=100, help_text='e.g., 10 days, 1 month')
    prescription_file = models.FileField(upload_to='digital_prescriptions/')
    notes = models.TextField(blank=True)
    verified = models.BooleanField(default=False)
    verified_by = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-prescription_date']
    
    def __str__(self):
        return f"Rx - {self.customer.name} - {self.medicine.name}"
    
    def is_valid(self):
        from django.utils import timezone
        return self.valid_until >= timezone.now().date() and self.verified
