from rest_framework import serializers
from .models import Genre, Actor, Movie, Comment, User


class MovieSerializerForGenre(serializers.ModelSerializer):
    class Meta:
        model = Movie
        exclude = ['genre',]

class MovieSerializerForActor(serializers.ModelSerializer):
    class Meta:
        model = Movie
        exclude = ['actors',]

class GenreSerializer(serializers.ModelSerializer):
    # movies = serializers.StringRelatedField(many=True)
    # movies = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    # movies = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='movie-detail')
    # movies = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    # url = serializers.HyperlinkedIdentityField(view_name='genre-detail')
    movies = MovieSerializerForGenre(many=True)

    class Meta:
        model = Genre
        fields = '__all__'

    def create(self, validated_data):
        movies = validated_data.pop("movies")
        genre = Genre.objects.create(**validated_data)
        for movie in movies:
            Movie.objects.create(genre=genre, **movie)
        return genre

    def update(self, instance, validated_data):
        movies = validated_data.pop("movies")

        instance.name = validated_data.get("name", instance.name)
        instance.save()

        instance.movies.all().delete()
        for movie_data in movies:
            Movie.objects.create(genre=instance, **movie_data)
        return instance


class ActorSerializer(serializers.ModelSerializer):
    # movies = serializers.StringRelatedField(many=True)
    # movies = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    # movies = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='movie-detail')
    # movies = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    # url = serializers.HyperlinkedIdentityField(view_name='actor-detail')
    movies = MovieSerializerForActor(many=True)


    class Meta:
        model = Actor
        fields = '__all__'

    def create(self, validated_data):
        movies = validated_data.pop("movies")
        actors = Actor.objects.create(**validated_data)
        for movie_data in movies:
            movie = Movie.objects.create(**movie_data)
            movie.actors.set([actors])
        return actors

    def update(self, instance, validated_data):
        movies = validated_data.pop("movies")
        instance.name = validated_data.get("name", instance.name)
        instance.birth_date = validated_data.get("birth_date", instance.birth_date)
        instance.save()
        for movie in instance.movies.all():
            movie.actors.remove(instance)

        for movie_data in movies:
            movie = Movie.objects.create(**movie_data)
            movie.actors.set([instance])
        return instance


class MovieSerializer(serializers.ModelSerializer):
    genre_write = serializers.ChoiceField(choices=Genre.objects.all(), write_only=True)
    actor_write = serializers.MultipleChoiceField(choices=Actor.objects.all(), write_only=True)

    class Meta:
        model = Movie
        fields = '__all__'
        depth = 2


    def create(self, validated_data):
        genre_write = validated_data.pop("genre_write")
        actor_write = validated_data.pop("actor_write")
        movie = Movie.objects.create(genre=genre_write, **validated_data)
        movie.actors.set(actor_write)
        movie.save()
        return movie

    def update(self, instance, validated_data):
        instance.genre = validated_data.pop("genre_write") or instance.genre
        actor_write = validated_data.pop("actor_write", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if actor_write:
            instance.actors.set(actor_write)
        return instance


class CommentSerializer(serializers.ModelSerializer):


    class Meta:
        model = Comment
        fields = ["id", "text", "user"]
        read_only_fields = ["user"]
        depth = 1


class MovieUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        exclude = ['image',]
        depth = 2

git config --global user.name "https://github.com/yigitaliyevshukurulloh36-debug"
git config --global user.email "yigitaliyevshukurulloh36@gmail.com"