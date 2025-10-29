from django.contrib import admin
from configapp.models import Category, Product, Suppliers, Order_details, Orders


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'category_name', 'description']
    list_display_links = ['category_name']
    search_fields = ['category_name']
    list_per_page = 20


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'product_name', 'category', 'suppliers', 'unit_price', 'photo']
    list_display_links = ['product_name']
    list_filter = ['category', 'suppliers']
    search_fields = ['product_name']
    list_per_page = 20
    readonly_fields = ['display_photo']

    def display_photo(self, obj):
        if obj.photo:
            return f'<img src="{obj.photo.url}" width="100" height="100" />'
        return "Rasm yo'q"

    display_photo.allow_tags = True
    display_photo.short_description = 'Rasm'


@admin.register(Suppliers)
class SuppliersAdmin(admin.ModelAdmin):
    list_display = ['id', 'company_name', 'contact_name', 'phone', 'city', 'country']
    list_display_links = ['company_name']
    search_fields = ['company_name', 'contact_name']
    list_filter = ['city', 'country']
    list_per_page = 20


@admin.register(Order_details)
class Order_detailsAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'unit_price', 'quantity', 'total_price']
    list_display_links = ['product']
    list_filter = ['product']
    list_per_page = 20

    def total_price(self, obj):
        return obj.unit_price * obj.quantity

    total_price.short_description = 'Jami Narx'


@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = ['id', 'order_date', 'required_date', 'order_dtls']
    list_display_links = ['id']
    list_filter = ['order_date']
    date_hierarchy = 'order_date'
    list_per_page = 20