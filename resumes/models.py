from django.db import models

# Create your models here.
from django.db import models
from accounts.models import User

class Resume(models.Model):
    user = models.ForeignKey(User,
                             on_delete=models.CASCADE)

    resume_file = models.FileField(
        upload_to='resumes/'
    )

    extracted_text = models.TextField(
        blank=True
    )

    skills = models.TextField(
        blank=True
    )

    ats_score = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    