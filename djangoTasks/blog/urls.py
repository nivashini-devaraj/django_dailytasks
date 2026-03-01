from django.urls import path
from .views import BlogPostListCreateView, BlogPostDetailView, get_comments_by_post, CommentCreateView,blog_detail_page
from .views import blog_home, add_blog
urlpatterns = [
    path('', blog_home, name='blog-home'),
    path('posts/', BlogPostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', BlogPostDetailView.as_view(), name='post-detail'),
    path('posts/<int:pk>/comments/', get_comments_by_post, name='post-comments'),
    path('comments/create/', CommentCreateView.as_view(), name='comment-create'),
    path('view/<int:pk>/', blog_detail_page, name='blog-detail-page'),
    path('add/', add_blog, name='add-blog'),

]
