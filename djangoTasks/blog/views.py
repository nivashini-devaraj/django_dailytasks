from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BlogPost, Comment
from .serializers import BlogPostSerializer, CommentSerializer
from django.shortcuts import render, get_object_or_404
from .models import BlogPost
from django.shortcuts import redirect

# CBV - List & Create
class BlogPostListCreateView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


# CBV - Retrieve, Update, Delete
class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


# FBV - Get all comments for specific blog post
@api_view(['GET'])
def get_comments_by_post(request, pk):
    comments = Comment.objects.filter(blog_post_id=pk)
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)


class CommentCreateView(generics.CreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


def blog_detail_page(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)

    if request.method == "POST":
        comment_text = request.POST.get("comment_text")
        if comment_text.strip():
            Comment.objects.create(blog_post=post, comment_text=comment_text)

    comments = post.comments.all()

    return render(request, 'blog/blog_detail.html', {
        'post': post,
        'comments': comments
    })


def add_blog(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        BlogPost.objects.create(title=title, content=content)
        return redirect('blog-home')

    return render(request, 'blog/add_blog.html')

def blog_home(request):
    posts = BlogPost.objects.all()
    return render(request, 'blog/blog_home.html', {'posts': posts})