from rest_framework import serializers
from syllabus.models import Topic
from ai_teacher.models import StudentProgress, Lesson, Question

class StudentTopicDashboardSerializer(serializers.Serializer):
    topic_id = serializers.IntegerField()
    title = serializers.CharField()
    lesson_available = serializers.BooleanField()
    questions_available = serializers.BooleanField()
    score = serializers.IntegerField()
    total_questions = serializers.IntegerField()
    status = serializers.CharField()
