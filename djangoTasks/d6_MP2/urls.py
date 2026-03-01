from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CategoryViewSet, mp2_home

router = DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'categories', CategoryViewSet)

urlpatterns = [
    path('', mp2_home, name='mp2-home'),
]

urlpatterns += router.urls