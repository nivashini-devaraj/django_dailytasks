from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet
from .views import d5sp1_dashboard

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='products')

urlpatterns = [
    path('', d5sp1_dashboard, name='d5sp1-dashboard'),
    path('api/', include(router.urls)),
]
