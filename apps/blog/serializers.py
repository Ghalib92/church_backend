from rest_framework import serializers

from .models import BlogPost


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = [
            "id",
            "title",
            "slug",
            "body",
            "author",
            "created_at",
            "is_published",
        ]
        read_only_fields = ["slug", "created_at"]
