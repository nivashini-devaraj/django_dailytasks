from rest_framework import viewsets
from .models import Student, Course
from .serializers import StudentSerializer, CourseSerializer
from django.shortcuts import render


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.prefetch_related('courses').all()
    serializer_class = StudentSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.prefetch_related('students').all()
    serializer_class = CourseSerializer


# Template Home View
def sp2_home(request):
    return render(request, 'd6_SP2/sp2_home.html')