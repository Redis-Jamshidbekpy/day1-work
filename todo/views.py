from django.shortcuts import render
from django.core.cache import cache
from django.http import JsonResponse

# Create your views here.
from .models import Product

def product_list(request):
    products = Product.objects.all()
    
    return JsonResponse({"products": list(products.values())}, safe=False)


def product_list2(request):
    cache_key = "products"

    products = cache.get(cache_key)
    print(products, "###########################")

    if products is None:
        products = list(Product.objects.values())
    
        print(products, "###########################")

        cache.set(
            cache_key,
            products,
            timeout=300
        )

    return JsonResponse({
        "products": products
    })