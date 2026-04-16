from django.conf import settings
from django.core.mail import send_mail
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from church_backend.api_responses import error_response, success_response

from .serializers import ContactMessageSerializer


class ContactMessageView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = ContactMessageSerializer(data=request.data)
        if not serializer.is_valid():
            return error_response(
                message="Message could not be sent",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        data = serializer.validated_data
        subject = (
            "Prayer Request - Grace Harbour Fellowship"
            if data["is_prayer_request"]
            else "Contact Message - Grace Harbour Fellowship"
        )
        body = (
            f"Name: {data['name']}\n"
            f"Email: {data['email']}\n"
            f"Phone: {data['phone']}\n"
            f"Prayer Request: {'Yes' if data['is_prayer_request'] else 'No'}\n\n"
            f"Message:\n{data['message']}"
        )

        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CHURCH_ADMIN_EMAIL],
                fail_silently=False,
            )
        except Exception as exc:
            return error_response(
                message="Unable to send message",
                errors={"email": [str(exc)]},
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return success_response(
            data=None,
            message="Message sent successfully",
            status_code=status.HTTP_200_OK,
        )

# Create your views here.
