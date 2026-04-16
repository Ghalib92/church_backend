from django.db import models


class Sermon(models.Model):
    title = models.CharField(max_length=255)
    pastor = models.CharField(max_length=255)
    date = models.DateField()
    description = models.TextField()
    audio_url = models.URLField(blank=True)
    thumbnail = models.ImageField(upload_to="sermons/thumbnails/", blank=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return self.title

# Create your models here.
