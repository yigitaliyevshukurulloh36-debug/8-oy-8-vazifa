from django.urls import path
from .views import (GenreListCreateAPIView, GenreOneByPK, MovieListCreateAPIView, MovieOneByPK,
                    ActorListCreateAPIView, ActorOneByPK, CommentListCreateAPIView, CommentOneByPK,
                    GenreIdByMovies, MoviesByActorAPIView)

urlpatterns = [
    path('genres/', GenreListCreateAPIView.as_view()),
    path('genres/<int:pk>/', GenreOneByPK.as_view(), name='genre-detail'),

    path('movies/', MovieListCreateAPIView.as_view()),
    path('movies/<int:pk>/', MovieOneByPK.as_view(), name='movie-detail'),

    path('actors/', ActorListCreateAPIView.as_view()),
    path('actors/<int:pk>/', ActorOneByPK.as_view(), name='actor-detail'),

    path('movie/<int:movie_id>/comments/', CommentListCreateAPIView.as_view()),
    path('movie/<int:movie_id>/comments/<int:comment_id>/', CommentOneByPK.as_view()),

    path('movies/genre/<int:pk>/', GenreIdByMovies.as_view()),
    path('movies/actor/<int:pk>/', MoviesByActorAPIView.as_view())
]