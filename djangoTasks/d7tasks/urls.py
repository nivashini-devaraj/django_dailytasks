from django.urls import path
from .views import *

urlpatterns = [
    # Template URLs
    path('', TaskListView.as_view(), name='task-list'),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('create/', TaskCreateView.as_view(), name='task-create'),
    path('update/<int:pk>/', TaskUpdateView.as_view(), name='task-update'),
    path('delete/<int:pk>/', TaskDeleteView.as_view(), name='task-delete'),

    # API URLs
    path('api/tasks/', TaskListCreateAPI.as_view(), name='api-task-list'),
    path('api/tasks/<int:pk>/', TaskRetrieveUpdateDeleteAPI.as_view(), name='api-task-detail'),
]