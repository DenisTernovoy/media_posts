from django.core.management.base import BaseCommand

from users.models import CustomUser


class Command(BaseCommand):
    def handle(self, *args, **options):
        user = CustomUser(
            username="admin",
            email="",
            birth_date="2018-01-01",
        )
        user.is_staff = True
        user.is_superuser = True
        user.set_password("admin")
        user.save()
