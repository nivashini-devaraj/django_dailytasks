from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProductViewSet,
    CategoryViewSet,
    CategoryModelViewSet,
    ProductReadOnlyViewSet,
    CustomerViewSet
)

router = DefaultRouter()
router.register(r'products', ProductViewSet,)
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'categories-auto', CategoryModelViewSet, basename='category-auto')
router.register(r'products-readonly', ProductReadOnlyViewSet, basename='product-readonly')
router.register(r'customers', CustomerViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
