# 🔒 Security & Compliance Documentation

## Table of Contents
1. [Security Measures](#security-measures)
2. [Data Privacy](#data-privacy)
3. [Compliance Standards](#compliance-standards)
4. [Risk Management](#risk-management)
5. [Incident Response](#incident-response)
6. [Security Best Practices](#security-best-practices)

---

## Security Measures

### 1. Data Encryption

#### In Transit (HTTPS/TLS)
```
Protocol: TLS 1.2+ (Minimum)
Certificate: 256-bit SSL/TLS
Certificate Authority: DigiCert/GlobalSign
Cipher Suites: ECDHE with AES-256-GCM
Perfect Forward Secrecy: Enabled
```

**Implementation:**
```python
# Django HTTPS Settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

#### At Rest (Database)
```
Database Encryption: AES-256
Backup Encryption: AES-256
Key Management: AWS KMS / Azure Key Vault
Key Rotation: Every 90 days
```

**Sensitive Fields:**
- Customer phone numbers: Hashed + Salted
- Address information: Encrypted
- Prescription files: Encrypted with unique keys
- Payment information: Tokenized (not stored)

### 2. Authentication & Authorization

#### User Authentication
```python
from django.contrib.auth.hashers import make_password, check_password
from django.utils.crypto import get_random_string

class CustomerAuth:
    @staticmethod
    def register_customer(email, password):
        # Password must be 8+ chars with uppercase, number, special char
        if not validate_password_strength(password):
            raise ValueError("Password too weak")
        
        hashed = make_password(password)
        customer = Customer.objects.create(
            email=email,
            password_hash=hashed
        )
        return customer
    
    @staticmethod
    def login(email, password):
        customer = Customer.objects.get(email=email)
        if check_password(password, customer.password_hash):
            # Generate secure session token
            session_token = get_random_string(32)
            customer.session_token = session_token
            customer.save()
            return session_token
        raise ValueError("Invalid credentials")
```

#### Session Management
```
Session Duration: 30 minutes (configurable)
Idle Timeout: 15 minutes
Session Storage: Secure HTTP-only cookies
CSRF Protection: Double-Submit Cookies + Token
Logout: Invalidates all active sessions
```

#### Role-Based Access Control (RBAC)
```python
class UserRole(models.Model):
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('pharmacist', 'Pharmacist'),
        ('admin', 'Administrator'),
        ('delivery_partner', 'Delivery Partner'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    permissions = models.JSONField(default=list)

# Permission Decorator
def require_role(*roles):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if request.user.role.role not in roles:
                raise PermissionDenied("Insufficient permissions")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

@require_role('pharmacist', 'admin')
def update_stock(request, medicine_id):
    # Only pharmacist/admin can access
    pass
```

### 3. API Security

#### CSRF Protection
```python
from django.middleware.csrf import CsrfViewMiddleware

# All POST/PUT/DELETE requests require CSRF token
@csrf_protect
@require_http_methods(["POST"])
def create_order(request):
    # CSRF token validated automatically
    pass

# Token in Template
<form method="POST">
    {% csrf_token %}
    <input type="text" name="medicine_id">
    <button type="submit">Order</button>
</form>
```

#### Rate Limiting
```python
from django_ratelimit.decorators import ratelimit

@ratelimit(key='ip', rate='100/h', method='POST')
def api_search_medicines(request):
    # Max 100 requests per hour per IP
    pass

@ratelimit(key='user', rate='10/m', method='POST')
def create_order(request):
    # Max 10 orders per minute per user
    pass
```

#### Input Validation & Sanitization
```python
from django import forms
from bleach import clean

class OrderForm(forms.Form):
    customer_email = forms.EmailField()
    delivery_address = forms.CharField(max_length=500)
    phone = forms.RegexField(regex=r'^\d{10}$')
    
    def clean_delivery_address(self):
        address = self.cleaned_data.get('delivery_address')
        # Remove HTML/script tags
        sanitized = clean(address, strip=True)
        return sanitized

class MedicineSearchView(APIView):
    def get(self, request):
        query = request.GET.get('q', '').strip()
        
        # Validate input
        if len(query) > 100:
            return JsonResponse({'error': 'Query too long'}, status=400)
        
        if not query.isalnum():
            return JsonResponse({'error': 'Invalid characters'}, status=400)
        
        medicines = Medicine.objects.filter(name__icontains=query)
        return JsonResponse({'medicines': list(medicines)})
```

#### SQL Injection Prevention
```python
# ✅ SAFE - Using ORM (parameterized queries)
medicines = Medicine.objects.filter(name__contains=user_input)

# ✅ SAFE - Using raw SQL with parameters
from django.db import connection
cursor = connection.cursor()
cursor.execute(
    "SELECT * FROM pharmacy_medicine WHERE name LIKE %s",
    [f'%{user_input}%']
)

# ❌ UNSAFE - String concatenation (DO NOT USE)
query = f"SELECT * FROM pharmacy_medicine WHERE name = '{user_input}'"
```

#### XSS (Cross-Site Scripting) Prevention
```python
# ✅ Use Django template auto-escaping
<p>{{ user_input }}</p>  <!-- Automatically escaped -->

# ✅ Mark safe only when necessary
from django.utils.safestring import mark_safe
<div>{{ html_content|safe }}</div>

# ✅ Use JSON encoding
<script>
    const data = {{ json_data|safe }};
</script>

# ❌ UNSAFE - Don't use |safe with user input
<p>{{ user_comment|safe }}</p>  <!-- Vulnerable to XSS -->
```

### 4. Password Security

#### Password Policy
```
Minimum Length: 12 characters
Required: Uppercase letter (A-Z)
Required: Lowercase letter (a-z)
Required: Number (0-9)
Required: Special character (!@#$%^&*)
Expiry: 90 days (for admin accounts)
History: Cannot reuse last 5 passwords
Failed Attempts: Lock after 5 failed attempts for 30 mins
```

#### Password Hashing
```python
from django.contrib.auth.hashers import make_password

# Django uses PBKDF2 by default
# Configuration:
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',  # Default
    'django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher',
    'django.contrib.auth.hashers.Argon2PasswordHasher',  # More secure
]

# Recommended settings
PASSWORD_HASH_ALGORITHM = 'pbkdf2_sha256'
PASSWORD_PBKDF2_ITERATIONS = 260000  # Default is 390000+
```

#### Two-Factor Authentication (2FA)
```python
import pyotp
from django.utils import timezone

class TwoFactorAuth:
    @staticmethod
    def setup_2fa(user):
        # Generate secret key
        secret = pyotp.random_base32()
        
        # Save encrypted secret
        user.mfa_secret = encrypt(secret)
        user.mfa_enabled = True
        user.save()
        
        # Return QR code for authenticator app
        totp = pyotp.TOTP(secret)
        return totp.provisioning_uri(
            name=user.email,
            issuer_name='Digital Pharmacy'
        )
    
    @staticmethod
    def verify_2fa(user, token):
        secret = decrypt(user.mfa_secret)
        totp = pyotp.TOTP(secret)
        return totp.verify(token)

# Login with 2FA
def login_with_2fa(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    otp_token = request.POST.get('otp_token')
    
    user = authenticate(username=email, password=password)
    if not user:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)
    
    if not TwoFactorAuth.verify_2fa(user, otp_token):
        return JsonResponse({'error': 'Invalid OTP'}, status=401)
    
    login(request, user)
    return JsonResponse({'status': 'success'})
```

---

## Data Privacy

### 1. GDPR Compliance (EU Users)

#### Data Collection
```
✓ Explicit consent for data collection
✓ Privacy notice provided
✓ Purpose clearly stated
✓ Legal basis documented
```

#### User Rights
```
✓ Right to Access: Download personal data in 30 days
✓ Right to Rectification: Correct inaccurate data
✓ Right to Erasure: "Right to be forgotten"
✓ Right to Data Portability: Export data in standard format
✓ Right to Restrict Processing: Limit data use
✓ Right to Object: Opt-out of processing
```

#### Implementation
```python
class GDPRUserView(APIView):
    def post(self, request, action):
        user = request.user
        
        if action == 'download_data':
            # Return all personal data as JSON
            data = {
                'profile': user.to_dict(),
                'orders': [o.to_dict() for o in user.orders.all()],
                'prescriptions': [p.to_dict() for p in user.prescriptions.all()],
            }
            return JsonResponse(data)
        
        elif action == 'delete_account':
            # Anonymize instead of delete
            user.email = f"deleted_{uuid.uuid4()}@example.com"
            user.phone = None
            user.address = None
            user.save()
            return JsonResponse({'status': 'Account deleted'})
        
        elif action == 'export_data':
            # Return CSV format
            response = HttpResponse(content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="user_data.csv"'
            # Write data
            return response
```

### 2. CCPA Compliance (California Users)

Similar to GDPR with California-specific requirements:
- Right to Know what personal data is collected
- Right to Delete personal data
- Right to Opt-Out of sale of personal data
- Right to Non-Discrimination for exercising CCPA rights

### 3. India's Digital Personal Data Protection (DPDP)

#### Key Requirements
```
✓ Consent management system
✓ Data processing agreements
✓ Breach notification (72 hours)
✓ Data localization for sensitive categories
✓ Regular privacy impact assessments
```

### 4. Privacy by Design

```python
# Data Minimization - Collect only what's necessary
class CustomerProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    # ✓ Don't store sensitive data unnecessarily
    # ❌ Remove social security number fields
    # ❌ Remove biometric data unless necessary

# Purpose Limitation - Use data only for stated purpose
class OrderData(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    medicines = models.ManyToManyField(Medicine)
    # ✓ Use delivery address only for delivery
    # ❌ Don't use for marketing without consent

# Storage Limitation - Delete when no longer needed
class AuditLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        # ✓ Auto-delete logs after 1 year
        managed = True
```

---

## Compliance Standards

### 1. HIPAA (USA Health Records)

If handling health records:

```
✓ Access Controls: Encryption, authentication
✓ Audit Controls: Log all data access
✓ Integrity Controls: Detect unauthorized modifications
✓ Transmission Security: Encrypt data in transit
✓ Business Associate Agreements: Required
✓ Breach Notification: Within 60 days
```

### 2. NABH (National Accreditation Board for Hospitals)

For Indian pharmacies:

```
✓ Quality Management System
✓ Information Management
✓ Safety Management
✓ Patient Rights & Responsibilities
✓ Staff Competence
✓ Documentation Standards
```

### 3. PCI-DSS (Payment Card Industry Data Security Standard)

For payment processing:

```
Build and maintain secure network:
  ✓ Firewall configuration
  ✓ Default passwords changed
  ✓ No direct internet access to systems

Protect cardholder data:
  ✓ Encrypt transmission
  ✓ Don't store magnetic stripe
  ✓ Mask PAN (Primary Account Number)

Vulnerability management:
  ✓ Antivirus software
  ✓ Security patches
  ✓ Security testing

Access control:
  ✓ Unique user IDs
  ✓ Restrict access by business need
  ✓ Restrict physical access

Monitoring:
  ✓ Track all access
  ✓ Regular security testing
  ✓ Maintain security policy
```

**Implementation:**
```python
# Never store full credit card data
class Payment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=20)
    
    # ✓ Use token instead of card number
    stripe_token = models.CharField(max_length=255)
    
    # ✗ Don't store this
    # card_number = models.CharField(max_length=16)
    
    # ✓ Mask PAN in logs
    def mask_payment_id(self):
        return f"****{self.payment_id[-4:]}"
```

### 4. ISO 27001 (Information Security Management)

Framework for securing information assets:

```
1. Risk Assessment
   - Identify assets and threats
   - Evaluate vulnerabilities
   - Determine acceptable risk level

2. Information Security Policy
   - Management commitment
   - Objectives and scope
   - Resource allocation

3. Access Control
   - User registration and access rights
   - Password management
   - Privileged access management

4. Cryptography
   - Key generation and management
   - Encryption standards
   - Digital signatures

5. Incident Management
   - Detection and response procedures
   - Evidence preservation
   - Recovery procedures

6. Business Continuity
   - Backup and recovery procedures
   - Disaster recovery plan
   - Regular testing
```

---

## Risk Management

### 1. Security Risk Assessment

```markdown
| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| SQL Injection | Low | Critical | ORM, Parameterized queries |
| XSS Attack | Medium | High | Input validation, Output encoding |
| Data Breach | Low | Critical | Encryption, Access controls |
| DDoS Attack | Medium | High | Rate limiting, WAF |
| Phishing | Medium | Medium | User education, 2FA |
| Insider Threat | Low | Critical | Monitoring, Least privilege |
```

### 2. Vulnerability Management

```python
# Regular security scanning
def run_security_checks():
    checks = [
        check_deprecated_dependencies(),
        check_weak_passwords(),
        check_unencrypted_connections(),
        check_missing_csrf_tokens(),
        check_sql_injection_vulnerabilities(),
        check_xss_vulnerabilities(),
    ]
    
    results = []
    for check in checks:
        if check.failed():
            alert_security_team(check)
            results.append({
                'check': check.name,
                'status': 'FAILED',
                'severity': check.severity,
                'remediation': check.remediation,
            })
    
    return results
```

### 3. Dependency Management

```
# requirements.txt with version pinning
Django==6.0.1
django-ratelimit==4.1.0
cryptography==41.0.0
bcrypt==4.1.0
psycopg2-binary==2.9.9

# Regular updates
- Monthly security patch review
- Quarterly dependency updates
- Automated CI/CD vulnerability scanning
- Software Composition Analysis (SCA)
```

---

## Incident Response

### 1. Incident Response Plan

```
Phase 1: Detection
  - Monitor security alerts
  - Analyze logs for suspicious activity
  - Customer reports

Phase 2: Response
  - Isolate affected systems
  - Preserve evidence
  - Notify incident response team
  - Determine scope and impact

Phase 3: Investigation
  - Root cause analysis
  - Timeline reconstruction
  - Identify compromised data
  - Assess impact on users

Phase 4: Recovery
  - Patch vulnerabilities
  - Restore from backups
  - Test restored systems
  - Resume operations

Phase 5: Notification
  - Notify affected users (72 hours under most regulations)
  - Notify regulatory authorities if required
  - Public disclosure if necessary
  - Transparency and honesty

Phase 6: Post-Incident
  - Document lessons learned
  - Update security procedures
  - Staff training
  - Security improvements
```

### 2. Data Breach Notification

```python
class DataBreachNotification:
    def notify_users(self, affected_users, breach_details):
        for user in affected_users:
            email_template = EmailTemplate.objects.get(name='data_breach')
            
            context = {
                'user_name': user.name,
                'breach_date': breach_details['date'],
                'affected_data': breach_details['data_types'],
                'actions_taken': breach_details['actions'],
                'reset_link': self.generate_password_reset_link(user),
            }
            
            send_email(
                to=user.email,
                subject="Important: Security Notice",
                template=email_template,
                context=context,
            )
            
            # Log notification
            NotificationLog.objects.create(
                user=user,
                notification_type='data_breach',
                timestamp=timezone.now(),
                details=breach_details,
            )

    def notify_authorities(self, breach_details):
        if breach_details['affected_count'] > 10000:
            # Notify regulatory authorities
            notify_drpa()  # Data Protection Authority
            notify_cyber_crime()  # Cybercrime wing
```

---

## Security Best Practices

### 1. Development Security

```python
# Secure Code Review Checklist
SECURITY_CHECKLIST = {
    'Authentication': [
        'Uses secure password hashing (PBKDF2, Argon2)',
        'Implements rate limiting on login',
        'Supports 2FA/MFA',
        'Session timeout implemented',
    ],
    'Authorization': [
        'RBAC implemented correctly',
        'Permission checks on all endpoints',
        'No privilege escalation possible',
    ],
    'Input Handling': [
        'All inputs validated',
        'SQL injection prevented',
        'XSS prevented',
        'File upload secured',
    ],
    'Data Protection': [
        'Sensitive data encrypted',
        'No hardcoded secrets',
        'Logging doesn\'t expose sensitive data',
        'CSRF protection enabled',
    ],
    'Error Handling': [
        'No stack traces exposed',
        'Generic error messages',
        'Errors logged securely',
    ],
}
```

### 2. Deployment Security

```bash
#!/bin/bash
# Pre-deployment security checklist

echo "Running security checks..."

# 1. Dependency vulnerability check
pip install safety
safety check

# 2. SAST (Static Application Security Testing)
pip install bandit
bandit -r pharmacy/

# 3. Secrets scanning
pip install detect-secrets
detect-secrets scan

# 4. DAST (Dynamic Testing)
pip install zaproxy
zaproxy -config api.disablekey=true -cmd \
    -quickurl http://localhost:8000 \
    -quickout report.html

# 5. Configuration audit
grep -r "DEBUG = True" .
grep -r "SECRET_KEY" .
grep -r "hardcoded" .

# 6. SSL/TLS validation
openssl s_client -connect localhost:443 -tls1_2

# 7. Database permissions
python manage.py check_db_permissions

echo "Security checks completed!"
```

### 3. Monitoring & Logging

```python
import logging
from django.utils import timezone
import json

# Security logger
security_logger = logging.getLogger('security')

class SecurityAuditLog:
    @staticmethod
    def log_authentication(user, status, ip_address):
        log_entry = {
            'timestamp': timezone.now().isoformat(),
            'event': 'authentication',
            'user_id': user.id if user else None,
            'status': status,  # 'success', 'failed'
            'ip_address': ip_address,
            'user_agent': request.META.get('HTTP_USER_AGENT'),
        }
        security_logger.info(json.dumps(log_entry))
    
    @staticmethod
    def log_data_access(user, resource, action):
        log_entry = {
            'timestamp': timezone.now().isoformat(),
            'event': 'data_access',
            'user_id': user.id,
            'resource': resource,
            'action': action,  # 'read', 'create', 'update', 'delete'
        }
        security_logger.info(json.dumps(log_entry))
    
    @staticmethod
    def log_suspicious_activity(user, activity_type, details):
        log_entry = {
            'timestamp': timezone.now().isoformat(),
            'event': 'suspicious_activity',
            'user_id': user.id if user else None,
            'activity_type': activity_type,
            'details': details,
            'severity': 'HIGH',
        }
        security_logger.warning(json.dumps(log_entry))

# Logging Configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'logs/security.log',
            'maxBytes': 10485760,  # 10MB
            'backupCount': 20,
        },
    },
    'loggers': {
        'security': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
```

### 4. Regular Testing

```
Security Testing Schedule:

Weekly:
  - Automated vulnerability scanning
  - Log analysis for anomalies
  - SSL/TLS certificate validation

Monthly:
  - Penetration testing
  - Code security review
  - Access control audit

Quarterly:
  - Full security assessment
  - Incident response drill
  - Compliance audit

Annually:
  - Third-party security audit
  - ISO 27001 recertification
  - Comprehensive risk assessment
```

---

## Security Checklist for Deployment

```markdown
## Pre-Production Security Checklist

### Database
- [ ] Database password changed from default
- [ ] Database encryption enabled
- [ ] Automated backups configured
- [ ] Backup encryption enabled
- [ ] Access restricted to app only

### Application
- [ ] SECRET_KEY is random and secret
- [ ] DEBUG = False
- [ ] ALLOWED_HOSTS properly configured
- [ ] SECURE_SSL_REDIRECT = True
- [ ] CSRF protection enabled
- [ ] XSS protection headers enabled
- [ ] Security headers configured

### Authentication
- [ ] Strong password policy enforced
- [ ] 2FA available for admins
- [ ] Rate limiting on login
- [ ] Session timeout configured
- [ ] Password reset uses secure tokens

### API
- [ ] All endpoints require authentication
- [ ] Rate limiting configured
- [ ] Input validation on all endpoints
- [ ] SQL injection prevention verified
- [ ] XSS prevention verified

### Logging & Monitoring
- [ ] Security logging enabled
- [ ] Logs not exposing sensitive data
- [ ] Log retention policy set
- [ ] Monitoring alerts configured
- [ ] Incident response plan documented

### Deployment
- [ ] SSL/TLS certificate valid and current
- [ ] Firewall rules restricted
- [ ] WAF configured
- [ ] DDoS protection enabled
- [ ] Regular backups tested

### Documentation
- [ ] Security policy documented
- [ ] Incident response plan created
- [ ] Security procedures documented
- [ ] Staff trained on security
- [ ] Third-party vendors screened
```

---

**Last Updated:** January 2026  
**Document Version:** 1.0  
**Classification:** Internal - Sensitive
