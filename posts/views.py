from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from posts.models import Comment, Post
from posts.permissions import IsOwner
from posts.serializers import CommentSerializer, PostSerializer


class PostViewSet(ModelViewSet):
    """Вьюсет для модели поста"""

    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            self.permission_classes = [
                AllowAny,
            ]
        elif self.action in ["update", "destroy", "partial_update"]:
            self.permission_classes = [
                IsAdminUser | IsOwner,
            ]
        else:
            self.permission_classes = [
                IsAuthenticated,
            ]

        return super().get_permissions()


class CommentViewSet(ModelViewSet):
    """Вьюсет для модели комментария"""

    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            self.permission_classes = [
                AllowAny,
            ]
        elif self.action in ["update", "destroy", "partial_update"]:
            self.permission_classes = [
                IsAdminUser | IsOwner,
            ]
        else:
            self.permission_classes = [
                IsAuthenticated,
            ]

        return super().get_permissions()

    def get_queryset(self):
        post_pk = self.kwargs.get("post_pk")
        queryset = Comment.objects.filter(post=post_pk)

        return queryset

    def create(self, request, post_pk=None, *args, **kwargs):
        data = request.data.copy()
        data["post"] = post_pk

        serializer = self.get_serializer(data=data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)
