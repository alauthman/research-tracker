"""Create or update an administrator from environment variables (for hosts without a shell, e.g. Render free).

    ADMIN_EMAIL=admin ADMIN_PASSWORD=... python manage.py ensure_admin

Does nothing when ADMIN_PASSWORD is not set. The password is only read from the environment, never stored in code.
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or update the administrator account from ADMIN_EMAIL / ADMIN_PASSWORD."

    def handle(self, *args, **options):
        password = os.environ.get("ADMIN_PASSWORD")
        if not password:
            self.stdout.write("ensure_admin: ADMIN_PASSWORD not set, skipping.")
            return
        email = (os.environ.get("ADMIN_EMAIL") or "admin").strip().lower()
        user, created = get_user_model().objects.get_or_create(email=email, defaults={"full_name": "Administrator"})
        user.is_staff = user.is_superuser = user.is_active = True
        user.set_password(password)
        user.save()
        self.stdout.write(f"ensure_admin: {'created' if created else 'updated'} administrator '{email}'.")
