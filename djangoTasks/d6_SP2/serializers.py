from rest_framework import serializers
from .models import Student, Course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'description']


class StudentSerializer(serializers.ModelSerializer):

    # Nested courses (read)
    courses = CourseSerializer(many=True, read_only=True)

    # Write courses using PK
    course_ids = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        many=True,
        source='courses',
        write_only=True
    )

    class Meta:
        model = Student
        fields = ['id', 'name', 'courses', 'course_ids']