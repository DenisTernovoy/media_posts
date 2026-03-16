from datetime import date

from rest_framework.exceptions import ValidationError


class BirthValidator:
    """Валидатор для проверки возраста пользователя"""

    def __call__(self, author):
        today = date.today()
        age = today.year - author.birth_date.year

        # Проверяем, был ли день рождения в текущем году
        if (today.month, today.day) < (author.birth_date.month, author.birth_date.day):
            age -= 1  # Если день рождения еще не наступил

        if age < 18:
            raise ValidationError("Публиковать посты можно только от 18 лет")


class TitleValidator:
    """Валидатор для проверки отсутствия запрещенных слов в заголовке поста"""

    FORBIDDEN_WORDS = ["ерунда", "глупость", "чепуха"]

    def __init__(self, title):
        self.title = title

    def __call__(self, value):
        title = dict(value).get("title")
        title_split = title.lower().split()

        for word in title_split:
            if word in self.FORBIDDEN_WORDS:
                raise ValidationError(
                    "В заголовке не может быть запрещенных слов: ерунда, глупость, чепуха"
                )
