from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Syllabus(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    class_name = models.CharField(max_length=50)
    subject = models.CharField(max_length=100)
    raw_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.class_name} - {self.subject}"


class Topic(models.Model):
    syllabus = models.ForeignKey(Syllabus, on_delete=models.CASCADE, related_name="topics")
    title = models.CharField(max_length=200)
    order = models.IntegerField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title
