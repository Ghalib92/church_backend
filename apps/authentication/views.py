from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenRefreshView

from church_backend.api_responses import error_response, success_response

from .serializers import AdminLoginSerializer, AdminTokenRefreshSerializer


class AdminLoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = AdminLoginSerializer(data=request.data, context={"request": request})
        if not serializer.is_valid():
            return error_response(
                message="Login failed",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return success_response(
            data=serializer.validated_data["tokens"] | {"user": serializer.validated_data["user"]},
            message="Login successful",
            status_code=status.HTTP_200_OK,
        )


class AdminTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]
    serializer_class = AdminTokenRefreshSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return error_response(
                message="Token refresh failed",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return success_response(
            data=serializer.validated_data,
            message="Token refreshed successfully",
            status_code=status.HTTP_200_OK,
        )
