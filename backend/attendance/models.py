from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class ClassSchedule(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    class_name = models.CharField(max_length=50)
    day_of_week = models.CharField(max_length=10)  # Monday, Tuesday, etc
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.teacher} - {self.subject} ({self.day_of_week})"


class TeacherAttendance(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    schedule = models.ForeignKey(ClassSchedule, on_delete=models.CASCADE)
    is_taken = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default="pending")  # taken / missed
    marked_at = models.DateTimeField(auto_now_add=True)

