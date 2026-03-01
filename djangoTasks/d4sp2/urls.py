from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet
router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='d4sp2-categories')
router.register(r'products', ProductViewSet, basename='d4sp2-products')
urlpatterns = router.urls