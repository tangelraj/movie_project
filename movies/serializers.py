# movies/serializers.py
from rest_framework import serializers
from .models import Movie, Review, Genre, Actor

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = "__all__"

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = "__all__"

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'

    def create(self, validated_data):
        # Pop ManyToMany fields
        actors_data = validated_data.pop('actors', [])
        genre_data = validated_data.pop('genre', None)

        # Create movie without M2M
        movie = Movie.objects.create(**validated_data)

        # Handle genre (if it's FK)
        if genre_data:
            movie.genre = genre_data
            movie.save()

        # Handle actors (M2M)
        if actors_data:
            movie.actors.set(actors_data)

        return movie
    
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
