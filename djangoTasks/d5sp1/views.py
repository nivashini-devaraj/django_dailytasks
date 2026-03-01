from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer
from django_filters import rest_framework as filters
from django.shortcuts import render
from rest_framework.pagination import PageNumberPagination


class ProductFilter(filters.FilterSet):
    price_min = filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = filters.NumberFilter(field_name='price', lookup_expr='lte')
    category = filters.CharFilter(field_name='category', lookup_expr='icontains')
    class Meta:
        model = Product
        fields = ['price_min', 'price_max', 'category']

        from rest_framework.pagination import PageNumberPagination


class ProductPagination(PageNumberPagination):
    page_size = 5


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = (SearchFilter, OrderingFilter, DjangoFilterBackend)
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'name']
    filterset_class = ProductFilter
    pagination_class = ProductPagination



def d5sp1_dashboard(request):
    return render(request, 'd5sp1/d5sp1_dashboard.html')