from django.contrib import admin
# movies/admin.py
from .models import Genre, Movie, Review, Actor


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    filter_horizontal = ("genres",)
    
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "movie", "reviewer", "rating", "created_at")
    list_filter = ('rating',)

filter_horizontal = ()