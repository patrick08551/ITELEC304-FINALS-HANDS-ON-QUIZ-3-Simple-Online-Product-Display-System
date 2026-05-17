from django.shortcuts import render
from .models import Product


def product_list(request):
    """Retrieves all Product objects and passes them to the template."""
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})