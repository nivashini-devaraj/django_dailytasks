from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import render
from rest_framework.renderers import JSONRenderer, BrowsableAPIRenderer

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    renderer_classes = [JSONRenderer, BrowsableAPIRenderer]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['price']
    search_fields = ['name', 'category']
    ordering_fields = ['price', 'name']
    ordering = ['name']


def home(request):
    return render(request, 'd5mp1.html')
