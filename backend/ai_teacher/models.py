from django.db import models
from syllabus.models import Topic
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Lesson(models.Model):
    topic = models.OneToOneField(Topic, on_delete=models.CASCADE, related_name="lesson")
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lesson for {self.topic.title}"

class Question(models.Model):
    topic = models.ForeignKey("syllabus.Topic", on_delete=models.CASCADE, related_name="questions")
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(max_length=1)  # A/B/C/D
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Q: {self.question_text[:40]}"

class StudentAnswer(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=1)  # A/B/C/D
    is_correct = models.BooleanField()
    answered_at = models.DateTimeField(auto_now_add=True)


class StudentProgress(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    topic = models.ForeignKey("syllabus.Topic", on_delete=models.CASCADE)
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=0)
    status = models.CharField(max_length=20, default="incomplete")  # complete/incomplete
    updated_at = models.DateTimeField(auto_now=True)
