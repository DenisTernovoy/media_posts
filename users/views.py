from rest_framework.generics import (
    CreateAPIView,
    DestroyAPIView,
    RetrieveAPIView,
    UpdateAPIView,
)
from rest_framework.permissions import IsAdminUser, IsAuthenticated

from users.models import CustomUser
from users.permissions import IsOwner
from users.serializers import CreateUserSerializer, CustomUserRetrieveSerializer


class CustomUserCreate(CreateAPIView):
    """Контроллер для создания пользователя"""

    queryset = CustomUser.objects.all()
    serializer_class = CreateUserSerializer


class CustomUserRetrieve(RetrieveAPIView):
    """Контроллер для получения данных о пользователе"""

    queryset = CustomUser.objects.all()
    serializer_class = CustomUserRetrieveSerializer
    permission_classes = (IsAdminUser | IsAuthenticated,)


class CustomUserUpdate(UpdateAPIView):
    """Контроллер для изменения данных о пользователе"""

    queryset = CustomUser.objects.all()
    permission_classes = (IsAdminUser | IsOwner,)
    serializer_class = CustomUserRetrieveSerializer


class CustomUserDestroy(DestroyAPIView):
    """Контроллер для удаления пользователя"""

    queryset = CustomUser.objects.all()
    permission_classes = (IsAdminUser,)
