from rest_framework import viewsets
from .models import Blog, Comment
from .serializers import BlogSerializer, CommentSerializer
from django.shortcuts import render



class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.prefetch_related('comments').all()
    serializer_class = BlogSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    
def sp1_home(request):
    return render(request, 'd6_SP1/sp1_home.html')