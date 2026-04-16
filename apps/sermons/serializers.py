from rest_framework import serializers

from .models import Sermon


class SermonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sermon
        fields = [
            "id",
            "title",
            "pastor",
            "date",
            "description",
            "audio_url",
            "thumbnail",
            "is_published",
        ]
