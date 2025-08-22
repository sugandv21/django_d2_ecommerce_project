from django.shortcuts import render
from .models import Product, Category

def home(request):
    categories = Category.objects.all()
    return render(request, "shop/home.html", {"categories": categories})

def product_list(request):
    products = Product.objects.all()
    return render(request, "shop/product_list.html", {"products": products})
