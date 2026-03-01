from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Post, Category
from .serializers import PostSerializer, CategorySerializer
from django.shortcuts import render



class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    # Add categories
    @action(detail=True, methods=['post'])
    def add_category(self, request, pk=None):
        post = self.get_object()
        category_ids = request.data.get('category_ids', [])
        post.categories.add(*category_ids)
        return Response({"message": "Categories added"})

    # Remove categories
    @action(detail=True, methods=['post'])
    def remove_category(self, request, pk=None):
        post = self.get_object()
        category_ids = request.data.get('category_ids', [])
        post.categories.remove(*category_ids)
        return Response({"message": "Categories removed"})
    

def mp2_home(request):
    return render(request, 'd6_MP2/mp2_home.html')