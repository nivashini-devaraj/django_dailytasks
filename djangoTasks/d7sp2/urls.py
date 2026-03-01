from django.urls import path
from . import views

urlpatterns = [

    # App Home
    path("", views.app_home, name="d7sp2_home"),

    # Template CRUD
    path("users/", views.user_list, name="user_list"),
    path("users/create/", views.user_create, name="user_create"),
    path("users/update/<int:pk>/", views.user_update, name="user_update"),
    path("users/delete/<int:pk>/", views.user_delete, name="user_delete"),

    # API Versioning
    path("api/<str:version>/register/", views.RegisterUserAPI.as_view()),
    path("api/<str:version>/users/<int:pk>/", views.UserDetailAPI.as_view()),
    path("api/<str:version>/login/", views.ObtainAuthTokenAPI.as_view()),
]