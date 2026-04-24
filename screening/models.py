from django.db import models

class Resume(models.Model):
    name = models.CharField(max_length=100)
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True)

    def __str__(self):
        return self.name
