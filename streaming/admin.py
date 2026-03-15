from django.contrib import admin
from .models import Movie, UserProfile


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'genre', 'rating', 'release_date', 'is_featured']
    list_filter = ['genre', 'is_featured']
    search_fields = ['title', 'description']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user']
    filter_horizontal = ['favorite_movies']
