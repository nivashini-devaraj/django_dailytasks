from rest_framework import serializers
from .models import Post, Category


# Category Serializer
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


# Post Serializer
class PostSerializer(serializers.ModelSerializer):

    # Nested categories (read)
    categories = CategorySerializer(many=True, read_only=True)

    # Write using PK
    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        many=True,
        source='categories',
        write_only=True
    )

    # String representation
    category_names = serializers.StringRelatedField(
        source='categories',
        many=True,
        read_only=True
    )

    class Meta:
        model = Post
        fields = [
            'id',
            'title',
            'content',
            'publish_date',
            'categories',
            'category_ids',
            'category_names',
        ]