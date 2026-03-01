from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Book, Movie
from .serializers import ProductSerializer, BookSerializer, MovieSerializer
from .filters import MovieFilter

from django.shortcuts import render
from rest_framework.renderers import JSONRenderer, BrowsableAPIRenderer


# Template Views

def task_list(request):
    return render(request, 'd5tasks/task_list.html')


# Task 1 – SearchFilter

class ProductSearchView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


# Task 2 – Multiple Parameters

class BookFilterView(generics.ListAPIView):
    renderer_classes = [JSONRenderer]

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['author', 'publication_date']


# Task 3 – OrderingFilter

class ProductOrderingView(generics.ListAPIView):
    renderer_classes = [JSONRenderer, BrowsableAPIRenderer]

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [OrderingFilter]
    ordering_fields = ['price', 'name']


# Task 4 – Custom django-filter

class MovieFilterView(generics.ListAPIView):
    renderer_classes = [JSONRenderer]

    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = MovieFilter


# Task 5 – Combined Filters

class ProductCombinedView(generics.ListAPIView):
    renderer_classes = [JSONRenderer]

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'price']
    search_fields = ['name']
    ordering_fields = ['created_at']
