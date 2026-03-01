from django.urls import path
from .views import ProductListCreateView, home

urlpatterns = [
    path('', home, name='home'),
    path('products/', ProductListCreateView.as_view(), name='product-list'),
]
