from django.urls import path
from . import views

urlpatterns = [

    # App Home
    path("", views.app_home, name="d7sp1_home"),

    # Template CRUD
    path("posts/", views.post_list, name="post_list"),
    path("posts/create/", views.post_create, name="post_create"),
    path("posts/update/<int:pk>/", views.post_update, name="post_update"),
    path("posts/delete/<int:pk>/", views.post_delete, name="post_delete"),

    # API Version 1
    path("api/<str:version>/posts/", views.BlogListCreateAPI.as_view()),
    path("api/<str:version>/posts/<int:pk>/", views.BlogRetrieveUpdateDeleteAPI.as_view()),
]