from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


class CustomUser(AbstractUser):
    """Кастомная модель пользователя"""

    username = models.CharField(max_length=30, unique=True, verbose_name="Логин")
    phone = models.CharField(max_length=20, null=True, blank=True, verbose_name="Номер")
    email = models.EmailField(verbose_name="Эл.почта")
    birth_date = models.DateField(verbose_name="Дата рождения")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["-created_at"]
