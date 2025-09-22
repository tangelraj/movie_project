# movies/views.py
from rest_framework import viewsets, filters
from .models import Movie, Review, Genre, Actor
from .serializers import MovieSerializer, ReviewSerializer, GenreSerializer, ActorSerializer

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

class ActorViewSet(viewsets.ModelViewSet):   # 👈 Add this
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all().prefetch_related("genres")
    serializer_class = MovieSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "actors"]
    ordering_fields = ["release_date"]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all().order_by('-created_at')   # ✅ correct field
   # 👈 force ordering
    serializer_class = ReviewSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['movie__title', 'reviewer']
    ordering_fields = ['rating', 'date']
