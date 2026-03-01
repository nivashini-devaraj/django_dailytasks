from django.urls import path
from . import views

urlpatterns = [
    path('', views.app_home, name='d7mp1_home'),

    # Web CRUD
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.book_add, name='book_add'),
    path('books/<int:pk>/edit/', views.book_edit, name='book_edit'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
    
    path('api/v1/books/', views.BookListCreateVersionedAPIView.as_view(), name='book_list_v1'),
    path('api/v1/books/<int:pk>/', views.BookRetrieveUpdateDestroyVersionedAPIView.as_view(), name='book_detail_v1'),
    path('api/v2/books/', views.BookListCreateVersionedAPIView.as_view(), name='book_list_v2'),
    path('api/v2/books/<int:pk>/', views.BookRetrieveUpdateDestroyVersionedAPIView.as_view(), name='book_detail_v2'),

    # Original API endpoint (for backwards compatibility with tests)
    path('api/books/', views.BookListCreateVersionedAPIView.as_view(), name='book_list_create'),
    path('api/books/<int:pk>/', views.BookRetrieveUpdateDestroyVersionedAPIView.as_view(), name='book_detail'),
]
