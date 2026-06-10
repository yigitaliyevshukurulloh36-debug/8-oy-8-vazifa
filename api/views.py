from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, get_object_or_404
from  .serializers import (GenreSerializer, MovieSerializer, ActorSerializer, CommentSerializer,
                           MovieUserSerializer)

from .models import Genre, Actor, Movie, Comment
from .permission import MyIsAuthenticatedOrReadOnly, CommentAuthorPermission

from rest_framework import permissions


class GenreListCreateAPIView(ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

class GenreOneByPK(RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class ActorListCreateAPIView(ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer

class ActorOneByPK(RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class MovieListCreateAPIView(ListCreateAPIView):
    queryset = Movie.objects.all()
    permission_classes = [MyIsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.request.user and self.request.user.is_staff:
            return MovieSerializer
        return MovieUserSerializer


class MovieOneByPK(RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    permission_classes = [MyIsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.request.user and self.request.user.is_staff:
            return MovieSerializer
        return MovieUserSerializer


class CommentListCreateAPIView(ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]
    lookup_url_kwarg = 'comment_id'

    def get_queryset(self):
        return Comment.objects.filter(movie_id=self.kwargs.get("movie_id"))

    def perform_create(self, serializer):
        movie = get_object_or_404(Movie, pk=self.kwargs.get("movie_id"))
        serializer.validated_data['user'] = self.request.user
        serializer.validated_data['movie'] = movie
        serializer.save()
        return serializer



class CommentOneByPK(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [
        MyIsAuthenticatedOrReadOnly,
        CommentAuthorPermission,
    ]
    lookup_url_kwarg = 'comment_id'


class GenreIdByMovies(ListCreateAPIView):
    serializer_class = MovieSerializer

    def get_queryset(self):
        genre_id = self.kwargs.get("pk")
        return Movie.objects.filter(genre_id=genre_id)

class MoviesByActorAPIView(ListCreateAPIView):
    serializer_class = MovieSerializer

    def get_queryset(self):
        actor_id = self.kwargs.get("pk")
        return Movie.objects.filter(actors__id=actor_id)
