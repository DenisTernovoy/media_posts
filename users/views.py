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
    queryset = CustomUser.objects.all()
    serializer_class = CreateUserSerializer


class CustomUserRetrieve(RetrieveAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserRetrieveSerializer
    permission_classes = (IsAdminUser | IsAuthenticated,)


class CustomUserUpdate(UpdateAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = (IsAdminUser | IsOwner,)
    serializer_class = CustomUserRetrieveSerializer


class CustomUserDestroy(DestroyAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = (IsAdminUser,)
