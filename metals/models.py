from django.db import models
from django.conf import settings

class Company(models.Model):
    name = models.CharField(max_length=255)
    tin = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Metal(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    unit = models.CharField(max_length=20, default='kg')

    def __str__(self):
        return f"{self.name} ({self.unit})"

class Lot(models.Model):
    STATUS_CHOICES = [
        ('open','Open'),
        ('reserved','Reserved'),
        ('sold','Sold'),
        ('cancelled','Cancelled')
    ]
    seller = models.ForeignKey(Company, on_delete=models.CASCADE)
    metal = models.ForeignKey(Metal, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=18, decimal_places=3)
    price_per_unit = models.DecimalField(max_digits=18, decimal_places=2)
    currency = models.CharField(max_length=10, default='IRR')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.metal.name} - {self.quantity} {self.metal.unit} @ {self.price_per_unit} {self.currency}"

class Transaction(models.Model):
    lot = models.ForeignKey(Lot, on_delete=models.SET_NULL, null=True)
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=18, decimal_places=3)
    total_price = models.DecimalField(max_digits=20, decimal_places=2)
    status = models.CharField(max_length=20, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"TX-{self.id} {self.total_price}"
