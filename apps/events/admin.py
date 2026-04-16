from django.contrib import admin

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "time", "location", "is_published")
    list_filter = ("is_published", "date")
    search_fields = ("title", "location")

# Register your models here.
