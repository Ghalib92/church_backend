from django.db import models


class Donation(models.Model):
    TITHE = "Tithe"
    OFFERING = "Offering"
    BUILDING_FUND = "Building Fund"
    MISSIONS = "Missions"

    CATEGORY_CHOICES = [
        (TITHE, "Tithe"),
        (OFFERING, "Offering"),
        (BUILDING_FUND, "Building Fund"),
        (MISSIONS, "Missions"),
    ]

    STATUS_SUCCESS = "success"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = [
        (STATUS_SUCCESS, "Success"),
        (STATUS_FAILED, "Failed"),
    ]

    donor_name = models.CharField(max_length=255)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    paystack_reference = models.CharField(max_length=255, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return f"{self.donor_name} - {self.paystack_reference}"

# Create your models here.
