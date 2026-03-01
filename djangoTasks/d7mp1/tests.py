from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Book
from rest_framework import status
from django.urls import reverse

class BookAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='testpass')
        self.admin = User.objects.create_superuser(username='admin', password='adminpass', email='admin@test.com')
        self.book = Book.objects.create(title='Book1', author='Author1', published_date='2023-01-01')

    def test_get_books_authenticated(self):
        self.client.login(username='tester', password='testpass')
        response = self.client.get(reverse('book_list_create'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_books_unauthenticated(self):
        response = self.client.get(reverse('book_list_create'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_book(self):
        self.client.login(username='tester', password='testpass')
        data = {'title': 'Book2', 'author': 'Author2', 'published_date': '2023-02-01'}
        response = self.client.post(reverse('book_list_create'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_book(self):
        self.client.login(username='tester', password='testpass')
        data = {'title': 'Book1 Updated', 'author': 'Author1', 'published_date': '2023-01-01'}
        response = self.client.put(reverse('book_detail', args=[self.book.id]), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_book_non_admin(self):
        self.client.login(username='tester', password='testpass')
        response = self.client.delete(reverse('book_detail', args=[self.book.id]))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_book_admin(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.delete(reverse('book_detail', args=[self.book.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


# Tests for versioning and throttling
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Book
import time

class BookVersionThrottleAPITestCase(APITestCase):
    def setUp(self):
        # Users
        self.user = User.objects.create_user(username='tester', password='testpass')
        self.admin = User.objects.create_superuser(username='admin', password='adminpass', email='admin@test.com')
        # Book
        self.book = Book.objects.create(title='Book1', author='Author1', published_date='2023-01-01')

    # Versioning tests
    def test_url_path_versioning(self):
        self.client.force_login(self.user)
        url_v1 = reverse('book_list_v1')
        url_v2 = reverse('book_list_v2')
        res_v1 = self.client.get(url_v1)
        res_v2 = self.client.get(url_v2)
        self.assertEqual(res_v1.status_code, status.HTTP_200_OK)
        self.assertEqual(res_v2.status_code, status.HTTP_200_OK)

    def test_query_param_versioning(self):
        self.client.force_login(self.user)
        url = reverse('book_list_create') + '?version=1'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_header_versioning(self):
        self.client.force_login(self.user)
        url = reverse('book_list_create')
        response = self.client.get(url, HTTP_X_API_VERSION='2')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Throttling tests
    def test_user_throttle(self):
        self.client.force_login(self.user)
        url = reverse('book_list_create')
        # 5 allowed requests
        for i in range(5):
            response = self.client.get(url)
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # 6th request should fail with 429
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_throttle_reset(self):
        self.client.force_login(self.user)
        url = reverse('book_list_create')
        # Hit limit
        for i in range(5):
            self.client.get(url)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
        # Wait 61 seconds for reset
        time.sleep(2)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)