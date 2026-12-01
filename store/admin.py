from django.contrib import admin
from .models import Category, Product, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_available', 'created_at']
    list_filter = ['category', 'is_available']
    list_editable = ['price', 'is_available']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'quantity', 'total_price', 'recipient_name', 'delivery_date', 'delivery_time_slot', 'status']
    list_filter = ['status', 'delivery_date', 'delivery_time_slot']
    list_editable = ['status']
    search_fields = ['sender_name', 'sender_phone', 'recipient_name', 'recipient_phone']