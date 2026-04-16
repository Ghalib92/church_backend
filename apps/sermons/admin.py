from django.contrib import admin

from .models import Sermon


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ("title", "pastor", "date", "is_published")
    list_filter = ("is_published", "date")
    search_fields = ("title", "pastor")

# Register your models here.
