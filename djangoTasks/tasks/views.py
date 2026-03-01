from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from .models import Task
from .serializers import TaskSerializer


# CBV - List & Create (with filtering)
class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer

    def get_queryset(self):
        queryset = Task.objects.all()
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset


# CBV - Retrieve, Update, Delete
class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer


# FBV - Mark task as completed
@api_view(['POST'])
def mark_task_completed(request, pk):
    try:
        task = Task.objects.get(pk=pk)
        task.status = 'Completed'
        task.save()
        return Response({"message": "Task marked as completed"})
    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=404)


# Template View
def tasks_home(request):
    return render(request, 'tasks/tasks_home.html')