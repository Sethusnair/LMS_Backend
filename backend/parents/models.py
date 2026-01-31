from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Parent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="parent_student")

    def __str__(self):
        return f"{self.user.username} -> {self.student.username}"
