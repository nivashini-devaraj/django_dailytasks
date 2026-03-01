from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, CourseViewSet, sp2_home

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'courses', CourseViewSet)

urlpatterns = [
    path('', sp2_home, name='sp2-home'),
]

urlpatterns += router.urls