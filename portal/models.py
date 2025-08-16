from django.db import models
from django.contrib.auth.models import User

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customerprofile')
    contact_number = models.CharField(max_length=15, blank=True)
    place = models.CharField(max_length=100, blank=True)
    average_income = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class MobileInfo(models.Model):
    name = models.CharField(max_length=120)
    manufacturer = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    features = models.TextField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} — {self.manufacturer}"

class Order(models.Model):
    DELIVERY_CHOICES = [
        ('home', 'Home Delivery'),
        ('pickup', 'Pickup'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE)
    mobile = models.ForeignKey(MobileInfo, on_delete=models.CASCADE)
    delivery_type = models.CharField(max_length=20, choices=DELIVERY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    card_last4 = models.CharField(max_length=4, blank=True)  # stored when card entered (non-gateway)
    payment_ref = models.CharField(max_length=60, blank=True)  # Razorpay/Stripe payment id
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.mobile.name}"
