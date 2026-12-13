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

        current = os.getenv("DEMO_ADMIN_RENAME_FROM", "").strip()
        if current:
            return self.rename_staff(current, user.username, password_hash)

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

    def rename_staff(self, current, target, password_hash):
        # Never create or promote a user during a credential change.
        from django.db import IntegrityError, transaction
        from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken

        try:
            with transaction.atomic():
                account = User.objects.select_for_update().filter(
                    username=current, is_active=True, is_staff=True, is_superuser=False
                ).first()
                if account is None:
                    self.stdout.write("Staff rename skipped: source unavailable.")
                    return
                if User.objects.filter(username__iexact=target).exclude(pk=account.pk).exists():
                    self.stderr.write("Staff rename blocked: username taken.")
                    return
                account.username = target
                account.password = password_hash
                account.save(update_fields=["username", "password"])
                for token in OutstandingToken.objects.filter(user=account):
                    BlacklistedToken.objects.get_or_create(token=token)
        except IntegrityError:
            self.stderr.write("Staff rename rolled back. Existing users unchanged.")
            return
        self.stdout.write("Staff login updated successfully.")
