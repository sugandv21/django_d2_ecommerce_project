from django.contrib import admin
from .models import Category, Product, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "in_stock", "category")
    list_filter = ("in_stock", "category")
    search_fields = ("name",)


class ProductInline(admin.TabularInline):
    model = Order.products.through
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")
    inlines = [ProductInline]   # show products inside Order form
    exclude = ("products",)     # prevent duplication in admin
    search_fields = ("id",)
    list_filter = ("created_at",)
