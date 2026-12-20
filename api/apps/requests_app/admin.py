from django.contrib import admin

from .models import LibraryRequest


@admin.register(LibraryRequest)
class LibraryRequestAdmin(admin.ModelAdmin):
    list_display = ["document", "user", "status", "created_at"]
    list_filter = ["status", "created_at"]
    list_editable = ["status"]
    search_fields = ["document__name", "user__username"]
