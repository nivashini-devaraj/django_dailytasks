from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import BlogPost


class BlogAPITest(APITestCase):

    def setUp(self):
        self.post = BlogPost.objects.create(
            title="Test Title",
            content="Test Content",
            author="Tester"
        )

    def test_get_posts(self):
        response = self.client.get("/d7sp1/api/v1/posts/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_post(self):
        data = {
            "title": "New Post",
            "content": "New Content",
            "author": "New Author"
        }
        response = self.client.post("/d7sp1/api/v1/posts/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_post(self):
        data = {
            "title": "Updated",
            "content": "Updated Content",
            "author": "Updated Author"
        }
        response = self.client.put(f"/d7sp1/api/v1/posts/{self.post.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_post(self):
        response = self.client.delete(f"/d7sp1/api/v1/posts/{self.post.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)