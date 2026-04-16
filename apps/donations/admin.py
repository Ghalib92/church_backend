from django.contrib import admin

from .models import Donation


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("donor_name", "email", "amount", "category", "status", "created_at")
    list_filter = ("category", "status", "created_at")
    search_fields = ("donor_name", "email", "paystack_reference")

# Register your models here.
