from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from posts.models import Comment, Post
from posts.validators import BirthValidator, TitleValidator


class PostSerializer(serializers.ModelSerializer):
    """Сериализатор для модели поста"""

    class Meta:
        model = Post
        fields = (
            "id",
            "title",
            "content",
            "image",
            "author",
        )
        read_only_fields = (
            "id",
            "author",
        )
        validators = [TitleValidator("title")]

    def validate(self, data):
        author = self.context["request"].user
        validator = BirthValidator()
        validator(author)

        if Post.objects.filter(title=data["title"], author=author).exists():
            raise ValidationError("Такой пост уже существует")

        return data

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        post = Post(**validated_data)
        post.save()

        return post


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор для модели комментария"""

    class Meta:
        model = Comment
        fields = (
            "id",
            "post",
            "author",
            "text",
        )
        read_only_fields = (
            "id",
            "author",
        )

    def validate(self, data):
        author = self.context["request"].user

        if Comment.objects.filter(
            text=data["text"], post=data["post"], author=author
        ).exists():
            raise ValidationError("Вы уже оставляли подобный комментарий")

        return data

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        comment = Comment(**validated_data)
        comment.save()

        return comment
