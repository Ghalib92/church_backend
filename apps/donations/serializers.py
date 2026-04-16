from decimal import Decimal

from rest_framework import serializers

from .models import Donation


class DonationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = [
            "id",
            "donor_name",
            "email",
            "amount",
            "category",
            "paystack_reference",
            "status",
            "created_at",
        ]


class DonationInitiateSerializer(serializers.Serializer):
    donor_name = serializers.CharField(max_length=255)
    email = serializers.EmailField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2, min_value=Decimal("1.00"))
    category = serializers.ChoiceField(choices=Donation.CATEGORY_CHOICES)


class DonationVerifySerializer(serializers.Serializer):
    reference = serializers.CharField(max_length=255)
