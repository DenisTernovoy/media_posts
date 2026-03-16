from rest_framework import serializers

from users.models import CustomUser
from users.validators import EmailValidator, PasswordValidator


class CreateUserSerializer(serializers.ModelSerializer):
    """Сериализатор для регистрации пользователя"""

    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ("username", "email", "birth_date", "phone", "password")
        validators = [
            PasswordValidator("password"),
            EmailValidator("email"),
        ]

    def create(self, validated_data):

        password = validated_data.pop("password")
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()

        return user


class CustomUserRetrieveSerializer(serializers.ModelSerializer):
    """Сериализатор для просмотра/изменения данных о пользователе"""

    class Meta:
        model = CustomUser
        fields = ("username", "email", "birth_date", "phone")
