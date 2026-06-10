from django.contrib import admin
from .models import Genre, Actor, Movie, Comment

admin.site.register([Genre, Actor, Movie, Comment])