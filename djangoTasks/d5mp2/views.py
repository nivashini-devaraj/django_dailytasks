from rest_framework import viewsets
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render
from .models import Movie
from .serializers import MovieSerializer
from .filters import MovieFilter
from .pagination import MovieLimitOffsetPagination


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    pagination_class = MovieLimitOffsetPagination

    filter_backends = [
        DjangoFilterBackend,
        filters.OrderingFilter,
    ]

    filterset_class = MovieFilter

    ordering_fields = ['release_date', 'rating']

    ordering = ['-rating', 'release_date']



def d5mp2_movie_dashboard(request):
    movies = Movie.objects.all().order_by('-rating', 'release_date')
    return render(request, 'd5mp2/dashboard.html', {'movies': movies})
