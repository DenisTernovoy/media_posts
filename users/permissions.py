from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):
    """Проверка на владельца"""

    def has_object_permission(self, request, view, obj):
        return obj == request.user
