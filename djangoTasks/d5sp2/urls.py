from rest_framework.routers import DefaultRouter
from .views import BlogPostViewSet, d5sp2_blog_dashboard
from django.urls import path, include


router = DefaultRouter()
router.register(r'blogposts', BlogPostViewSet)
urlpatterns = router.urls


urlpatterns = [
    path('', d5sp2_blog_dashboard, name='d5sp2-dashboard'),
    path('api/', include(router.urls)),
]