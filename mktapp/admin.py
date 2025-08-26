from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import *

class ContactAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'subject')
    list_filter=("is_resolved","created_at")
    
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'product_type', 'unit','d_unit')
    list_filter = ('product_type', 'category')  # 🧃 Add filtering
    search_fields = ('name', 'description')     # 🔍 Enable search

    # To make 'unit' displayable, add it as a method
    def unit(self, obj):
        return obj.unit
    unit.short_description = 'Unit'  # Column header name





# Register your models here.
admin.site.register(Useradd)
admin.site.register(Category)
admin.site.register(Product,ProductAdmin)

admin.site.register(Contact,ContactAdmin)


# Srikar
# srikar@123