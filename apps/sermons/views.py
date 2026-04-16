from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny, IsAdminUser

from church_backend.api_responses import success_response

from .models import Sermon
from .serializers import SermonSerializer


class SermonViewSet(viewsets.ModelViewSet):
    serializer_class = SermonSerializer
    queryset = Sermon.objects.all()

    def get_queryset(self):
        queryset = Sermon.objects.all()
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(is_published=True)

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return success_response(serializer.data, message="Sermons retrieved successfully")

    def retrieve(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())
        return success_response(serializer.data, message="Sermon retrieved successfully")

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return success_response(
            serializer.data,
            message="Sermon created successfully",
            status_code=status.HTTP_201_CREATED,
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        serializer = self.get_serializer(self.get_object(), data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return success_response(serializer.data, message="Sermon updated successfully")

    def destroy(self, request, *args, **kwargs):
        self.get_object().delete()
        return success_response(message="Sermon deleted successfully", status_code=status.HTTP_200_OK)
