from rest_framework import serializers

from posts.models import Comment, Post
from posts.validators import BirthValidator, TitleValidator


class PostSerializer(serializers.ModelSerializer):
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

        return data

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        post = Post(**validated_data)
        post.save()

        return post


class CommentSerializer(serializers.ModelSerializer):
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

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        comment = Comment(**validated_data)
        comment.save()

        return comment
