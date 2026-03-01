"""
URL configuration for djangoTasks project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from .views import home
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name= 'home'),
    path('employee/',include('employeeAPI.urls')),
    path('students/',include('students.urls')),
    path('blog/',include('blog.urls')),
    path('tasks/',include('tasks.urls')),

    # Authentication
    path('auth-learning/',include('auth_learning.urls')),
    path('api/jwt/login/', TokenObtainPairView.as_view(), name='jwt_login'),
    path('api/jwt/refresh/', TokenRefreshView.as_view(), name='jwt_refresh'),
    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),

    path('d3/', include('d3sp1.urls')),
    path('d3sp2/', include('d3sp2.urls')),
    path('d3mp1/', include('d3mp1.urls')),
    path('d3mp2/', include('d3mp2.urls')),

    path('d4mp1/', include('d4mp1.urls')),
    path('library/', include('d4mp2.urls')),

    path('api/', include('d4tasks.urls')),
    path('d4sp1/', include('d4sp1.urls')),
    path('d4sp2/', include('d4sp2.urls')),


    path('d5tasks/', include('d5tasks.urls')),
    path('d5mp1/', include('d5mp1.urls')),
    path('d5mp2/', include('d5mp2.urls')),

    path('d5sp1/', include('d5sp1.urls')),
    path('d5sp2/', include('d5sp2.urls')),

    path('d6tasks/', include('d6tasks.urls')),
    path('api/mp1/', include('d6_MP1.urls')),
    path('d6_MP1/', include('d6_MP1.urls')),
    path('api/mp2/', include('d6_MP2.urls')),
    path('d6_MP2/', include('d6_MP2.urls')),
    path('d6_SP1/', include('d6_SP1.urls')),
    path('api/sp1/', include('d6_SP1.urls')),
    path('d6_SP2/', include('d6_SP2.urls')),
    path('api/sp2/', include('d6_SP2.urls')),

    path('d7mp1/', include('d7mp1.urls')),
    path("d7sp1/", include("d7sp1.urls")),
    path("d7sp2/", include("d7sp2.urls")),
    path('d7tasks/', include('d7tasks.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]
