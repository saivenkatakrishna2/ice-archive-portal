import uuid
from django.db import models

class Testimony(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    anonymized_text = models.TextField()
    location = models.CharField(max_length=100)
    incident_type = models.CharField(max_length=100)
    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Testimony {self.id}"

class MediaFile(models.Model):
    testimony = models.ForeignKey(Testimony, on_delete=models.CASCADE)
    file_url = models.CharField(max_length=255)
    file_type = models.CharField(max_length=50)

    def __str__(self):
        return self.file_type

class Tag(models.Model):
    name = models.CharField(max_length=50)
    testimonies = models.ManyToManyField(Testimony)

    def __str__(self):
        return self.name
