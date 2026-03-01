from django.urls import path
from . import views

urlpatterns = [

    # Template
    path('', views.task_list, name='task_list'),

    # Task 1
    path('task1/', views.ProductSearchView.as_view(), name='task1'),

    # Task 2
    path('task2/', views.BookFilterView.as_view(), name='task2'),

    # Task 3
    path('task3/', views.ProductOrderingView.as_view(), name='task3'),

    # Task 4
    path('task4/', views.MovieFilterView.as_view(), name='task4'),

    # Task 5
    path('task5/', views.ProductCombinedView.as_view(), name='task5'),
]
