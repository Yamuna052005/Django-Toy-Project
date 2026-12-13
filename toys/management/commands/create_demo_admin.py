import os
from django.contrib.auth.hashers import identify_hasher
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create a dedicated storefront staff login once, without promoting existing users."

    def handle(self, *args, **options):
        username = os.getenv("DEMO_ADMIN_USERNAME", "").strip()
        encoded = os.getenv("DEMO_ADMIN_HASH_HEX", "")
        if not username or not encoded:
            self.stdout.write("Instructor provisioning disabled.")
            return
        try:
            password_hash = bytes.fromhex(encoded).decode("ascii")
            identify_hasher(password_hash).decode(password_hash)
            user = User(username=username, password=password_hash, is_staff=True)
            user.full_clean(validate_unique=False)
        except (ValueError, ValidationError, AssertionError, TypeError):
            self.stderr.write("Invalid instructor configuration. Account unchanged.")
            return

        account, created = User.objects.get_or_create(
            username=user.username,
            defaults={"password": password_hash, "is_staff": True, "is_superuser": False},
        )
        if created:
            self.stdout.write("Instructor staff account created.")
        elif account.is_active and account.is_staff and not account.is_superuser:
            self.stdout.write("Staff account already exists. No changes.")
        else:
            self.stderr.write("Username unavailable. Existing account unchanged.")
