from decimal import Decimal

import requests
from django.conf import settings
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.views import APIView

from church_backend.api_responses import error_response, success_response

from .models import Donation
from .paystack import PaystackClient
from .serializers import (
    DonationInitiateSerializer,
    DonationSerializer,
    DonationVerifySerializer,
)

VALID_DONATION_CATEGORIES = {choice[0] for choice in Donation.CATEGORY_CHOICES}


class DonationInitiateView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = DonationInitiateSerializer(data=request.data)
        if not serializer.is_valid():
            return error_response(
                message="Donation initiation failed",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        if not settings.PAYSTACK_SECRET_KEY:
            return error_response(
                message="Paystack is not configured",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        payload = {
            "email": serializer.validated_data["email"],
            "amount": int(serializer.validated_data["amount"] * Decimal("100")),
            "currency": "KES",
            "metadata": {
                "donor_name": serializer.validated_data["donor_name"],
                "category": serializer.validated_data["category"],
            },
        }
        if settings.PAYSTACK_CALLBACK_URL:
            payload["callback_url"] = settings.PAYSTACK_CALLBACK_URL

        try:
            response = PaystackClient().initialize_transaction(payload)
            response.raise_for_status()
        except requests.RequestException as exc:
            return error_response(
                message="Unable to initiate donation transaction",
                errors={"paystack": [str(exc)]},
                status_code=status.HTTP_502_BAD_GATEWAY,
            )

        response_data = response.json()
        if not response_data.get("status"):
            return error_response(
                message="Paystack rejected the donation initiation",
                errors=response_data,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        data = response_data.get("data", {})
        return success_response(
            data={
                "authorization_url": data.get("authorization_url"),
                "reference": data.get("reference"),
                "access_code": data.get("access_code"),
            },
            message="Donation initiated successfully",
            status_code=status.HTTP_200_OK,
        )


class DonationVerifyView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = DonationVerifySerializer(data=request.data)
        if not serializer.is_valid():
            return error_response(
                message="Donation verification failed",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        if not settings.PAYSTACK_SECRET_KEY:
            return error_response(
                message="Paystack is not configured",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        reference = serializer.validated_data["reference"]

        try:
            response = PaystackClient().verify_transaction(reference)
            response.raise_for_status()
        except requests.RequestException as exc:
            return error_response(
                message="Unable to verify donation transaction",
                errors={"paystack": [str(exc)]},
                status_code=status.HTTP_502_BAD_GATEWAY,
            )

        response_data = response.json()
        if not response_data.get("status"):
            return error_response(
                message="Paystack could not verify the transaction",
                errors=response_data,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        paystack_data = response_data.get("data", {})
        metadata = paystack_data.get("metadata") or {}
        category = metadata.get("category", Donation.OFFERING)
        if category not in VALID_DONATION_CATEGORIES:
            category = Donation.OFFERING
        donation, _ = Donation.objects.update_or_create(
            paystack_reference=paystack_data.get("reference", reference),
            defaults={
                "donor_name": metadata.get("donor_name", ""),
                "email": paystack_data.get("customer", {}).get("email", ""),
                "amount": Decimal(paystack_data.get("amount", 0)) / Decimal("100"),
                "category": category,
                "status": (
                    Donation.STATUS_SUCCESS
                    if paystack_data.get("status") == Donation.STATUS_SUCCESS
                    else Donation.STATUS_FAILED
                ),
            },
        )

        return success_response(
            data=DonationSerializer(donation).data,
            message="Donation verified successfully",
            status_code=status.HTTP_200_OK,
        )


class DonationListView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, *args, **kwargs):
        donations = Donation.objects.all().order_by("-created_at")
        return success_response(
            data=DonationSerializer(donations, many=True).data,
            message="Donations retrieved successfully",
            status_code=status.HTTP_200_OK,
        )
