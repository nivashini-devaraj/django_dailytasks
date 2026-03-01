from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet, CommentViewSet, sp1_home

router = DefaultRouter()
router.register(r'blogs', BlogViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('', sp1_home, name='sp1-home'),
]

urlpatterns += router.urls