from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet, BookViewSet, day6_home
from django.urls import path 
router = DefaultRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'books', BookViewSet)

urlpatterns = [
    path('', day6_home, name='day6-home'),
]

urlpatterns += router.urls
