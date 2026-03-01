from rest_framework import viewsets
from .models import Author, Book

from django.shortcuts import render


def day6_home(request):
    return render(request, 'd6tasks/day6_home.html')

from .serializers import (
    AuthorSerializer,
    BookNestedSerializer
)


# Author ViewSet
class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


# Book ViewSet
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookNestedSerializer