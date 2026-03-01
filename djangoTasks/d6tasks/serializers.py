from rest_framework import serializers
from .models import Author, Book


# Author Serializer
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


# Book Serializer - PrimaryKeyRelatedField
class BookPrimaryKeySerializer(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all()
    )

    class Meta:
        model = Book
        fields = '__all__'


# Book Serializer - StringRelatedField
class BookStringSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()

    class Meta:
        model = Book
        fields = '__all__'


# Book Serializer - HyperlinkedRelatedField

class BookHyperlinkedSerializer(serializers.HyperlinkedModelSerializer):
    author = serializers.HyperlinkedRelatedField(
        view_name='author-detail',
        read_only=True
    )

    class Meta:
        model = Book
        fields = ['url', 'id', 'title', 'published_date', 'author']

# Book Serializer - Nested Author
class BookNestedSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True
    )

    class Meta:
        model = Book
        fields = ['id', 'title', 'published_date', 'author', 'author_id']