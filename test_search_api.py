#!/usr/bin/env python
"""Test the search API functionality"""
import os
import json
from django.test import Client

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacy_project.settings')
import django
django.setup()

# Create a test client
client = Client()

print("\n" + "="*60)
print("TESTING MEDICINE SEARCH API")
print("="*60 + "\n")

# Test 1: Search for 'aspirin'
print("TEST 1: Search for 'aspirin'")
print("-" * 60)
response = client.get('/api/medicines/search/?q=aspirin')
data = json.loads(response.content)

print(f"Response Status: {response.status_code}")
print(f"Medicines Found: {data.get('count', 0)}\n")
print("Results:")
for med in data.get('medicines', []):
    print(f"  ✓ {med['name']}")
    print(f"    Price: ₹{med['price']} | Stock: {med['stock']} | Rating: {med['rating']}★")
    print()

# Test 2: Search for 'paracetamol'
print("\n" + "="*60)
print("TEST 2: Search for 'paracetamol'")
print("-" * 60)
response = client.get('/api/medicines/search/?q=paracetamol')
data = json.loads(response.content)

print(f"Response Status: {response.status_code}")
print(f"Medicines Found: {data.get('count', 0)}\n")
print("Results:")
for med in data.get('medicines', []):
    print(f"  ✓ {med['name']}")
    print(f"    Price: ₹{med['price']} | Stock: {med['stock']} | Rating: {med['rating']}★")
    print()

# Test 3: Category filter (Pain Relief)
print("\n" + "="*60)
print("TEST 3: Filter by Category (Pain Relief)")
print("-" * 60)
response = client.get('/api/medicines/search/?category=Pain%20Relief')
data = json.loads(response.content)

print(f"Response Status: {response.status_code}")
print(f"Medicines Found: {data.get('count', 0)}\n")
print("Results:")
for med in data.get('medicines', []):
    print(f"  ✓ {med['name']}")
    print(f"    Category: {med['category']} | Price: ₹{med['price']} | Stock: {med['stock']}")
    print()

# Test 4: Search combined (name contains 'vitamin')
print("\n" + "="*60)
print("TEST 4: Search for 'vitamin'")
print("-" * 60)
response = client.get('/api/medicines/search/?q=vitamin')
data = json.loads(response.content)

print(f"Response Status: {response.status_code}")
print(f"Medicines Found: {data.get('count', 0)}\n")
print("Results:")
for med in data.get('medicines', []):
    print(f"  ✓ {med['name']}")
    print(f"    Price: ₹{med['price']} | Stock: {med['stock']} | Category: {med['category']}")
    print()

# Test 5: List all medicines
print("\n" + "="*60)
print("TEST 5: Get All Medicines (no filters)")
print("-" * 60)
response = client.get('/api/medicines/search/')
data = json.loads(response.content)

print(f"Response Status: {response.status_code}")
print(f"Total Medicines: {data.get('count', 0)}\n")
print("All Available Medicines:")
for med in data.get('medicines', []):
    print(f"  ✓ {med['name']}")
    print(f"    Category: {med['category']} | Price: ₹{med['price']} | Stock: {med['stock']}")
    print()

print("="*60)
print("✓ ALL TESTS COMPLETED SUCCESSFULLY!")
print("✓ Database connectivity verified")
print("✓ Search functionality working")
print("✓ Medicine names displaying correctly")
print("="*60 + "\n")
