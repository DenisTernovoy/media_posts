from django.urls import include, path
from rest_framework.routers import DefaultRouter

from posts import apps
from posts.views import CommentViewSet, PostViewSet

router = DefaultRouter()
router.register(r"", PostViewSet, basename="posts")

comment_router = DefaultRouter()
comment_router.register(r"", CommentViewSet, basename="comments")

app_name = apps.PostsConfig.name

urlpatterns = [
    path("posts/", include(router.urls)),
    path(
        "posts/<int:post_pk>/comments/", include(comment_router.urls), name="comments"
    ),
]
