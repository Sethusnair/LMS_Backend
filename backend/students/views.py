from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from syllabus.models import Topic
from ai_teacher.models import StudentProgress, Lesson, Question
from .serializers import StudentTopicDashboardSerializer
from rest_framework.permissions import BasePermission

class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "student"

class StudentDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def get(self, request):
        student = request.user

        unique_titles = Topic.objects.values("title").distinct()
        dashboard_data = []

        for t in unique_titles:
            topic = Topic.objects.filter(title=t["title"]).first()

            lesson_exists = Lesson.objects.filter(topic=topic).exists()
            questions_exists = Question.objects.filter(topic=topic).exists()

            try:
                progress = StudentProgress.objects.get(student=student, topic=topic)
                score = progress.score
                total = progress.total_questions
                status = progress.status
            except StudentProgress.DoesNotExist:
                score = 0
                total = 0
                status = "not_started"

            dashboard_data.append({
                "topic_id": topic.id,
                "title": topic.title,
                "lesson_available": lesson_exists,
                "questions_available": questions_exists,
                "score": score,
                "total_questions": total,
                "status": status,
            })

        return Response({
            "student": student.username,
            "topics": dashboard_data
        })
