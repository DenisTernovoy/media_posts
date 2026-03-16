from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from users import apps
from users.views import (
    CustomUserCreate,
    CustomUserDestroy,
    CustomUserRetrieve,
    CustomUserUpdate,
)

app_name = apps.UsersConfig.name

urlpatterns = [
    path(
        "register/",
        CustomUserCreate.as_view(permission_classes=(AllowAny,)),
        name="register",
    ),
    path(
        "login/",
        TokenObtainPairView.as_view(permission_classes=(AllowAny,)),
        name="login",
    ),
    path(
        "token/refresh/",
        TokenRefreshView.as_view(permission_classes=(AllowAny,)),
        name="token_refresh",
    ),
    path("<int:pk>/", CustomUserRetrieve.as_view(), name="retrieve_user"),
    path("<int:pk>/update/", CustomUserUpdate.as_view(), name="update_user"),
    path("<int:pk>/destroy/", CustomUserDestroy.as_view(), name="destroy_user"),
]
