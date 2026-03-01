from rest_framework.routers import SimpleRouter
from .views import AuthorViewSet, BookViewSet

router = SimpleRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'books', BookViewSet)

urlpatterns = router.urls
