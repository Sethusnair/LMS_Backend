from rest_framework import serializers
from ai_teacher.models import StudentProgress

class ParentProgressSerializer(serializers.ModelSerializer):
    topic_title = serializers.CharField(source="topic.title", read_only=True)

    class Meta:
        model = StudentProgress
        fields = ["topic_title", "score", "total_questions", "status", "updated_at"]
