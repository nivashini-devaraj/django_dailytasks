from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User


class UserAPITest(APITestCase):

    def test_user_registration(self):
        data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "password123"
        }
        response = self.client.post("/d7sp2/api/v1/register/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_user_login(self):
        User.objects.create_user(username="test", password="pass123")
        data = {
            "username": "test",
            "password": "pass123"
        }
        response = self.client.post("/d7sp2/api/v1/login/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)