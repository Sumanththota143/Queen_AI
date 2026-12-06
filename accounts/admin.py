from django.contrib import admin

from django.contrib import admin
from .models import UserSettings


@admin.register(UserSettings)
class UserSettingsAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "preferred_name",
        "assistant_name",
        "personality",
        "language",
        "voice_type",
    )

    search_fields = ("user__username", "preferred_name")
