from .views import product_list, product_list2
from django.urls import path

urlpatterns = [
    path('products/', product_list, name='product_list'),
    path('products2/', product_list2, name='product_list2'),
    
]