from django.db import models

class Media(models.Model):
    TYPE_CHOICES = [
        ('text', 'Text'),
        ('audio', 'Audio'),
        ('video', 'Video'),
        ('images', 'Images'),
        ('youtube', 'YouTube'),
        ('link', 'Link'),
    ]

    title = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    url = models.URLField(blank=True, null=True)