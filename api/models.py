from django.db import models
from django.contrib.auth.models import User

class Genre(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name="Nomi")
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"


class Actor(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    birth_date = models.DateField(null=True, blank=True, verbose_name="tug'ilgan yili")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Aktiyor"
        verbose_name_plural = "Aktiyorlar"


class Movie(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    text = models.TextField(verbose_name="Tavsifi")
    duration = models.DurationField(help_text="Format: HH:MM:SS (Masalan 02:15:00)", verbose_name="Davomiyligi")
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name="movies", verbose_name="Janri")
    image = models.ImageField(upload_to='movie_media/', null=True, blank=True, verbose_name="Rasm")
    video = models.FileField(upload_to="movie_videos/", null=True, blank=True, verbose_name="Video")
    actors = models.ManyToManyField(Actor, related_name="movies", blank=True, verbose_name="Aktyorlar")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaxt")
    updated = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaxt")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kino"
        verbose_name_plural = "Kinolar"
        ordering = ["-created"]

class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="comments", verbose_name="Kino")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_comments", verbose_name="Foydalanuvchi")
    text = models.TextField(verbose_name="Izoh matni")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaxt")
    updated = models.DateTimeField(auto_now=True, verbose_name="Tahrirlangan vaxt")

    def __str__(self):
        return f"{self.user.username} - {self.movie.name}"

    class Meta:
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"
        ordering = ["-created"]
