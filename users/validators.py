import re

from rest_framework.validators import ValidationError


class PasswordValidator:
    """Валидатор для проверки пароля"""

    def __init__(self, password):
        self.password = password

    def __call__(self, value):
        password = dict(value).get(self.password)

        if len(password) < 8 or password.isdigit() or password.isalpha():
            raise ValidationError(
                "Пароль должен быть не менее 8 символов, а также должен включать в себя и цифры, и буквы"
            )


class EmailValidator:
    """Валидатор для проверки почты"""

    def __init__(self, email):
        self.email = email

    def __call__(self, value):
        email = dict(value).get(self.email)

        pattern = r"\w+@(yandex\.ru|mail\.ru)"
        if not bool(re.fullmatch(pattern, email)):
            raise ValidationError("Разрешены домены: mail.ru, yandex.ru")
