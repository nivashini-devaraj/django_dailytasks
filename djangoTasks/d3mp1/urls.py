from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

from .views import UserView, AdminView

urlpatterns += [
    path('api/user/', UserView.as_view()),
    path('api/admin/', AdminView.as_view()),
]
