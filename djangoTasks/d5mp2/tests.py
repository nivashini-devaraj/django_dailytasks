from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Movie
from datetime import date


class MovieAPITestCase(APITestCase):

    def setUp(self):
        self.movie = Movie.objects.create(
            title="Inception",
            genre="sci-fi",
            release_date=date(2010, 7, 16),
            rating=8.8
        )

        self.list_url = reverse('movie-list')
        self.detail_url = reverse('movie-detail', args=[self.movie.id])

    # GET TESTS

    def test_get_all_movies(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)

    def test_get_single_movie(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Inception")

    # POST TESTS

    def test_create_movie_success(self):
        data = {
            "title": "Interstellar",
            "genre": "sci-fi",
            "release_date": "2014-11-07",
            "rating": "8.6"
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Movie.objects.count(), 2)

    def test_create_movie_failure(self):
        data = {
            "title": "",
            "genre": "sci-fi",
            "release_date": "2014-11-07",
            "rating": "8.6"
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # PUT TESTS

    def test_update_movie_success(self):
        data = {
            "title": "Inception Updated",
            "genre": "sci-fi",
            "release_date": "2010-07-16",
            "rating": "9.0"
        }
        response = self.client.put(self.detail_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.title, "Inception Updated")

    def test_update_movie_failure(self):
        data = {
            "title": "",
            "genre": "sci-fi",
            "release_date": "2010-07-16",
            "rating": "9.0"
        }
        response = self.client.put(self.detail_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # DELETE TEST

    def test_delete_movie(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Movie.objects.count(), 0)
