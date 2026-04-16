from django.db import models


class Event(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)
    description = models.TextField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["date", "time", "-id"]

    def __str__(self):
        return f"{self.title} - {self.date}"

# Create your models here.
