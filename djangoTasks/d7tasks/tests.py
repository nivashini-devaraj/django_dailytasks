from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Task

class TaskAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.task = Task.objects.create(
            title="Test Task",
            description="Test Desc",
            owner=self.user
        )
        self.list_url = reverse('api-task-list')
        self.detail_url = reverse('api-task-detail', args=[self.task.id])

    def test_get_tasks_authenticated(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_get_tasks_unauthenticated(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 403)

    def test_create_task_success(self):
        self.client.login(username='testuser', password='testpass')
        data = {"title": "New Task"}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 2)

    def test_create_task_fail(self):
        self.client.login(username='testuser', password='testpass')
        data = {"title": ""}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, 400)

    def test_update_task(self):
        self.client.login(username='testuser', password='testpass')
        data = {"title": "Updated Task"}
        response = self.client.put(self.detail_url, data)
        self.assertEqual(response.status_code, 200)

    def test_delete_task(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Task.objects.count(), 0)