from django.urls import path
from d3sp2.views import ProductListCreateView
urlpatterns = [
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
]
