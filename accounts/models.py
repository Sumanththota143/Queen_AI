from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    email = models.EmailField(unique=True)

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email






from django.conf import settings
class UserSettings(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="queen_settings"
    )

    preferred_name = models.CharField(
        max_length=100,
        blank=True
    )

    assistant_name = models.CharField(
        max_length=50,
        default="QUEEN"
    )

    personality = models.CharField(
        max_length=50,
        default="friendly"
    )

    language = models.CharField(
        max_length=30,
        default="English"
    )

    voice_type = models.CharField(
        max_length=30,
        default="female"
    )

    timezone = models.CharField(
        max_length=50,
        default="Asia/Kolkata"
    )

    notifications_enabled = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Settings"
