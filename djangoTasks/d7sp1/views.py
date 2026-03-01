from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import generics
from .models import BlogPost
from .serializers import BlogPostSerializer


# -------------------------
# Template Views (CRUD UI)
# -------------------------

def app_home(request):
    return render(request, "d7sp1/app_home.html")


def post_list(request):
    posts = BlogPost.objects.all()
    return render(request, "d7sp1/post_list.html", {"posts": posts})


def post_create(request):
    if request.method == "POST":
        BlogPost.objects.create(
            title=request.POST["title"],
            content=request.POST["content"],
            author=request.POST["author"]
        )
        return redirect("post_list")
    return render(request, "d7sp1/post_form.html")


def post_update(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    if request.method == "POST":
        post.title = request.POST["title"]
        post.content = request.POST["content"]
        post.author = request.POST["author"]
        post.save()
        return redirect("post_list")
    return render(request, "d7sp1/post_form.html", {"post": post})


def post_delete(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    post.delete()
    return redirect("post_list")


# -------------------------
# API Views (Versioned)
# -------------------------

class BlogListCreateAPI(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


class BlogRetrieveUpdateDeleteAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer