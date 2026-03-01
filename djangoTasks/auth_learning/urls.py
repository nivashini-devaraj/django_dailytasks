from django.urls import path
from django.contrib.auth import views as auth_views
from .views import session_protected_api, basic_auth_api
from .views import auth_dashboard, session_entry
from .views import TokenLoginAPIView, TokenProtectedAPIView

from .views import JWTProtectedAPIView



urlpatterns = [
     path('login/', auth_views.LoginView.as_view(
        template_name='auth_learning/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('api/session/', session_protected_api, name='session_api'),
    path('api/basic/', basic_auth_api, name='basic_api'),


    path('', auth_dashboard, name='auth_dashboard'),
    path('session/', session_entry, name='session_entry'),

    path('api/token/login/', TokenLoginAPIView.as_view(), name='token_login'),
    path('api/token/protected/', TokenProtectedAPIView.as_view(), name='token_protected'),


    path('api/jwt/protected/', JWTProtectedAPIView.as_view()),


]
