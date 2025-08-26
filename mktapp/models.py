from django.db import models
# Create your models here.
from datetime import datetime
# Create your models here.
from django.db import models
from django.contrib.auth.models import User  # <-- add this line



class Useradd(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    Phonenumber=models.IntegerField(unique=True)
    
    def __str__(self):
        return f"{self.user.username} ({self.Phonenumber})"

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    PRODUCT_TYPE_CHOICES = (
        ('unpacked', 'Unpacked (kg)'),
        ('packed', 'Packed (pcs)'),
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    product_type = models.CharField(max_length=10, choices=PRODUCT_TYPE_CHOICES,default="packed")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    d_unit = models.CharField(max_length=50, default="kg")
    image_url = models.URLField()

    def __str__(self):
        return f"{self.name} ({self.get_product_type_display()})"

    @property
    def unit(self):
        return "kg/grm's" if self.product_type == "unpacked" else "pcs"
    @property
    def quantity_options(self):
        if self.product_type == "unpacked":
            return [
                ("250",'g'),
                ("500",'g'),
                ("1",'kg'),
                ("2",'kg'),
                ("4",'kg'),
                ("6",'kg'),
                ("8",'kg'),
                ("10",'kg'),
            ]
        else:
            return [
                ("1 ",'pcs'),
                ("2 ",'pcs'),
                ("4 ",'pcs'),
                ("6 ","pcs",),
                ("8 ","pcs"),
                ("10 ","pcs"),
            ]

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.FloatField()
    unit = models.CharField(max_length=50)
    
    def convert_t0_kg(self):
        if self.unit == 'g':
            return self.quantity / 1000
        elif self.unit == 'kg':
            return self.quantity
        return self.quantity

    def __str__(self):
        return f"{self.product.name} ({self.quantity} {self.unit})"
        

    
class Contact(models.Model):
    first_name = models.CharField(max_length=100, default='', blank=True)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(default='', blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    created_at=models.DateTimeField(default=datetime.now)
    is_resolved=models.BooleanField(default=False)
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"
    