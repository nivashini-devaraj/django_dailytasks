from rest_framework import viewsets
from .models import Customer, Product, Order
from django.shortcuts import render


from .serializers import (
    CustomerSerializer,
    ProductSerializer,
    OrderSerializer
)


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer



def mp1_home(request):
    return render(request, 'd6_MP1/mp1_home.html')