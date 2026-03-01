from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, d5mp2_movie_dashboard

router = DefaultRouter()
router.register(r'movies', MovieViewSet, basename='movie')

urlpatterns = [
    path('', d5mp2_movie_dashboard, name='d5mp2-dashboard'),  
    path('api/', include(router.urls)),                       
]
