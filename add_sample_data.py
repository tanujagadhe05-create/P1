#!/usr/bin/env python
"""Add sample medicine data to the database"""
import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacy_project.settings')
django.setup()

from pharmacy.models import Medicine, Customer, Pharmacy

def add_sample_medicines():
    """Add sample medicines to the database"""
    medicines = [
        {
            'name': 'Aspirin 500mg',
            'description': 'Pain reliever and anti-inflammatory',
            'detailed_info': 'Acetylsalicylic acid (Aspirin) is a nonsteroidal anti-inflammatory drug commonly used to reduce pain, fever, and inflammation.',
            'price': 45.00,
            'stock': 100,
            'category': 'Pain Relief',
            'dosage': '500mg',
            'strength': '500mg',
            'form': 'Tablet',
            'manufacturer': 'Bayer Healthcare',
            'country_origin': 'Germany',
            'batch_number': 'ASP001',
            'expiry_date': date.today() + timedelta(days=365),
            'manufactured_date': date.today() - timedelta(days=30),
            'active_ingredients': 'Acetylsalicylic Acid',
            'uses': 'Pain relief, fever reduction, heart health',
            'side_effects': 'Stomach upset, heartburn, minor bleeding',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC001',
            'rating': 4.5,
            'total_reviews': 150,
        },
        {
            'name': 'Paracetamol 500mg',
            'description': 'Fever and pain reducer',
            'detailed_info': 'Paracetamol (Acetaminophen) is an analgesic and antipyretic medication used to reduce fever and mild to moderate pain.',
            'price': 35.00,
            'stock': 150,
            'category': 'Pain Relief',
            'dosage': '500mg',
            'strength': '500mg',
            'form': 'Tablet',
            'manufacturer': 'GSK India',
            'country_origin': 'India',
            'batch_number': 'PAR002',
            'expiry_date': date.today() + timedelta(days=400),
            'manufactured_date': date.today() - timedelta(days=20),
            'active_ingredients': 'Paracetamol',
            'uses': 'Fever, headache, minor pain relief',
            'side_effects': 'Rare - liver problems with overdose',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC002',
            'rating': 4.8,
            'total_reviews': 280,
        },
        {
            'name': 'Amoxicillin 250mg',
            'description': 'Broad-spectrum antibiotic',
            'detailed_info': 'Amoxicillin is a penicillin-based antibiotic used to treat bacterial infections of the ear, nose, throat, urinary tract, and skin.',
            'price': 65.00,
            'stock': 75,
            'category': 'Antibiotics',
            'dosage': '250mg',
            'strength': '250mg',
            'form': 'Capsule',
            'manufacturer': 'Cipla Limited',
            'country_origin': 'India',
            'batch_number': 'AMX003',
            'expiry_date': date.today() + timedelta(days=350),
            'manufactured_date': date.today() - timedelta(days=40),
            'active_ingredients': 'Amoxicillin Trihydrate',
            'uses': 'Bacterial infections, throat infections, ear infections',
            'side_effects': 'Allergic reactions, diarrhea, nausea',
            'prescription_required': True,
            'fda_approved': True,
            'license_number': 'LIC003',
            'rating': 4.3,
            'total_reviews': 195,
        },
        {
            'name': 'Ibuprofen 400mg',
            'description': 'Anti-inflammatory pain reliever',
            'detailed_info': 'Ibuprofen is a nonsteroidal anti-inflammatory drug (NSAID) used to reduce fever, inflammation, and mild to moderate pain.',
            'price': 55.00,
            'stock': 120,
            'category': 'Pain Relief',
            'dosage': '400mg',
            'strength': '400mg',
            'form': 'Tablet',
            'manufacturer': 'Abbott Laboratories',
            'country_origin': 'USA',
            'batch_number': 'IBU004',
            'expiry_date': date.today() + timedelta(days=380),
            'manufactured_date': date.today() - timedelta(days=25),
            'active_ingredients': 'Ibuprofen',
            'uses': 'Pain, inflammation, fever, arthritis',
            'side_effects': 'Stomach upset, headache, dizziness',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC004',
            'rating': 4.6,
            'total_reviews': 220,
        },
        {
            'name': 'Vitamin D3 1000IU',
            'description': 'Vitamin D supplement for bone health',
            'detailed_info': 'Vitamin D3 (Cholecalciferol) is essential for calcium absorption, bone health, and immune system function.',
            'price': 120.00,
            'stock': 200,
            'category': 'Vitamins',
            'dosage': '1000IU',
            'strength': '1000IU',
            'form': 'Capsule',
            'manufacturer': 'Nature\'s Bounty',
            'country_origin': 'USA',
            'batch_number': 'VID005',
            'expiry_date': date.today() + timedelta(days=450),
            'manufactured_date': date.today() - timedelta(days=50),
            'active_ingredients': 'Cholecalciferol (Vitamin D3)',
            'uses': 'Bone health, calcium absorption, immunity',
            'side_effects': 'Rare - nausea with excessive intake',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC005',
            'rating': 4.7,
            'total_reviews': 310,
        },
        {
            'name': 'Metformin 500mg',
            'description': 'Diabetes management medication',
            'detailed_info': 'Metformin is a first-line medication for Type 2 diabetes that helps control blood sugar levels.',
            'price': 75.00,
            'stock': 85,
            'category': 'Diabetes',
            'dosage': '500mg',
            'strength': '500mg',
            'form': 'Tablet',
            'manufacturer': 'Merck Sharp & Dohme',
            'country_origin': 'USA',
            'batch_number': 'MET006',
            'expiry_date': date.today() + timedelta(days=400),
            'manufactured_date': date.today() - timedelta(days=35),
            'active_ingredients': 'Metformin Hydrochloride',
            'uses': 'Type 2 diabetes, blood sugar control, weight management',
            'side_effects': 'Nausea, diarrhea, metallic taste',
            'prescription_required': True,
            'fda_approved': True,
            'license_number': 'LIC006',
            'rating': 4.4,
            'total_reviews': 175,
        },
        {
            'name': 'Cetirizine 10mg',
            'description': 'Antihistamine for allergies',
            'detailed_info': 'Cetirizine is a second-generation antihistamine used to relieve symptoms of allergies like itching, runny nose, and watery eyes.',
            'price': 45.00,
            'stock': 130,
            'category': 'Cold & Cough',
            'dosage': '10mg',
            'strength': '10mg',
            'form': 'Tablet',
            'manufacturer': 'UCB Pharma',
            'country_origin': 'Belgium',
            'batch_number': 'CET007',
            'expiry_date': date.today() + timedelta(days=420),
            'manufactured_date': date.today() - timedelta(days=30),
            'active_ingredients': 'Cetirizine Dihydrochloride',
            'uses': 'Allergies, hay fever, hives, itching',
            'side_effects': 'Drowsiness, headache, dry mouth',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC007',
            'rating': 4.5,
            'total_reviews': 240,
        },
        {
            'name': 'Omeprazole 20mg',
            'description': 'Acid reflux and ulcer treatment',
            'detailed_info': 'Omeprazole is a proton pump inhibitor (PPI) used to reduce stomach acid for treating GERD and peptic ulcers.',
            'price': 85.00,
            'stock': 95,
            'category': 'Digestive',
            'dosage': '20mg',
            'strength': '20mg',
            'form': 'Capsule',
            'manufacturer': 'Astra Zeneca',
            'country_origin': 'Sweden',
            'batch_number': 'OME008',
            'expiry_date': date.today() + timedelta(days=380),
            'manufactured_date': date.today() - timedelta(days=40),
            'active_ingredients': 'Omeprazole',
            'uses': 'GERD, ulcer treatment, acid reflux',
            'side_effects': 'Headache, diarrhea, nausea',
            'prescription_required': True,
            'fda_approved': True,
            'license_number': 'LIC008',
            'rating': 4.6,
            'total_reviews': 165,
        },
        {
            'name': 'Atorvastatin 10mg',
            'description': 'Cholesterol-lowering medication',
            'detailed_info': 'Atorvastatin is a statin that reduces cholesterol levels and helps prevent heart disease.',
            'price': 95.00,
            'stock': 70,
            'category': 'Heart & Blood',
            'dosage': '10mg',
            'strength': '10mg',
            'form': 'Tablet',
            'manufacturer': 'Pfizer Inc',
            'country_origin': 'USA',
            'batch_number': 'ATO009',
            'expiry_date': date.today() + timedelta(days=390),
            'manufactured_date': date.today() - timedelta(days=45),
            'active_ingredients': 'Atorvastatin Calcium',
            'uses': 'High cholesterol, heart disease prevention, lipid control',
            'side_effects': 'Muscle pain, liver problems, fatigue',
            'prescription_required': True,
            'fda_approved': True,
            'license_number': 'LIC009',
            'rating': 4.4,
            'total_reviews': 155,
        },
        {
            'name': 'Loratadine 10mg',
            'description': 'Non-drowsy antihistamine',
            'detailed_info': 'Loratadine is a non-sedating antihistamine for treating allergic reactions, urticaria, and hay fever.',
            'price': 50.00,
            'stock': 110,
            'category': 'Cold & Cough',
            'dosage': '10mg',
            'strength': '10mg',
            'form': 'Tablet',
            'manufacturer': 'Schering-Plough',
            'country_origin': 'USA',
            'batch_number': 'LOR010',
            'expiry_date': date.today() + timedelta(days=410),
            'manufactured_date': date.today() - timedelta(days=28),
            'active_ingredients': 'Loratadine',
            'uses': 'Allergies, hay fever, urticaria, itching',
            'side_effects': 'Headache, dry mouth, fatigue',
            'prescription_required': False,
            'fda_approved': True,
            'license_number': 'LIC010',
            'rating': 4.7,
            'total_reviews': 290,
        },
    ]
    
    created_count = 0
    for med_data in medicines:
        medicine, created = Medicine.objects.get_or_create(
            name=med_data['name'],
            defaults=med_data
        )
        if created:
            created_count += 1
            print(f"✓ Created: {medicine.name}")
        else:
            print(f"✓ Already exists: {medicine.name}")
    
    return created_count

def add_sample_customers():
    """Add sample customers"""
    customers = [
        {
            'name': 'Raj Kumar',
            'email': 'raj.kumar@email.com',
            'phone': '9876543210',
            'address': '123 Main Street',
            'city': 'Mumbai',
            'pincode': '400001',
        },
        {
            'name': 'Priya Sharma',
            'email': 'priya.sharma@email.com',
            'phone': '9876543211',
            'address': '456 Park Avenue',
            'city': 'Delhi',
            'pincode': '110001',
        },
        {
            'name': 'Amit Patel',
            'email': 'amit.patel@email.com',
            'phone': '9876543212',
            'address': '789 Business Park',
            'city': 'Bangalore',
            'pincode': '560001',
        },
    ]
    
    created_count = 0
    for cust_data in customers:
        customer, created = Customer.objects.get_or_create(
            email=cust_data['email'],
            defaults=cust_data
        )
        if created:
            created_count += 1
            print(f"✓ Created customer: {customer.name}")
        else:
            print(f"✓ Customer already exists: {customer.name}")
    
    return created_count

def add_sample_pharmacy():
    """Add sample pharmacy info"""
    pharmacy_data = {
        'name': 'Digital Pharmacy Solutions',
        'registration_number': 'REG-2024-001',
        'license_number': 'LIC-2024-001',
        'license_expiry': date.today() + timedelta(days=365),
        'email': 'info@digitalpharmacy.com',
        'phone': '1234567890',
        'phone_alternate': '0987654321',
        'website': 'https://www.digitalpharmacy.com',
        'street_address': '100 Pharmacy Road',
        'city': 'Mumbai',
        'state': 'Maharashtra',
        'pincode': '400001',
        'country': 'India',
        'owner_name': 'Dr. Rajesh Verma',
        'owner_phone': '9876543200',
        'pharmacist_name': 'Ms. Anjali Gupta',
        'pharmacist_license': 'PHARM-2020-101',
        'established_year': 2015,
        'gmp_certified': True,
        'iso_certified': 'ISO 9001:2015',
        'fda_registered': True,
        'whitelisted': True,
        'home_delivery': True,
        'cash_on_delivery': True,
        'online_payment': True,
        'prescription_verification': True,
        'about': 'Leading digital pharmacy providing authentic medicines with home delivery',
        'mission': 'To make quality healthcare accessible and affordable to everyone',
        'specialization': 'Chronic disease medications, antibiotics, vitamins',
        'support_email': 'support@digitalpharmacy.com',
        'emergency_contact': '1800-PHARMACY',
    }
    
    pharmacy, created = Pharmacy.objects.get_or_create(
        registration_number=pharmacy_data['registration_number'],
        defaults=pharmacy_data
    )
    
    if created:
        print(f"✓ Created pharmacy: {pharmacy.name}")
        return 1
    else:
        print(f"✓ Pharmacy already exists: {pharmacy.name}")
        return 0

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Adding Sample Data to Database")
    print("="*50 + "\n")
    
    print("Adding Medicines...")
    med_count = add_sample_medicines()
    print(f"Medicines: {med_count} new items added\n")
    
    print("Adding Customers...")
    cust_count = add_sample_customers()
    print(f"Customers: {cust_count} new items added\n")
    
    print("Adding Pharmacy Information...")
    pharm_count = add_sample_pharmacy()
    print(f"Pharmacy: {pharm_count} new items added\n")
    
    print("="*50)
    print("✓ Sample data addition completed!")
    print("="*50 + "\n")
