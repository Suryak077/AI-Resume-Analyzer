from django.db import models

# Create your models here.
from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=100)

    company = models.CharField(max_length=100)

    description = models.TextField()

    required_skills = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )