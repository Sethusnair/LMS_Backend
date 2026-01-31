from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from syllabus.models import Topic
from .models import Lesson
from .serializers import LessonSerializer
from .services import ollama_generate_lesson
from .models import Question
from .serializers import QuestionSerializer
from .services import ollama_generate_questions, parse_questions
from .models import StudentAnswer, StudentProgress, Question
from .serializers import StudentProgressSerializer

class GenerateLessonView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, topic_id):
        topic = Topic.objects.get(id=topic_id)

        # If already generated, return it
        if hasattr(topic, "lesson"):
            serializer = LessonSerializer(topic.lesson)
            return Response(serializer.data)

        content = ollama_generate_lesson(topic.title)

        lesson = Lesson.objects.create(
            topic=topic,
            content=content
        )

        serializer = LessonSerializer(lesson)
        return Response(serializer.data)


class GetLessonView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, topic_id):
        lesson = Lesson.objects.get(topic_id=topic_id)
        serializer = LessonSerializer(lesson)
        return Response(serializer.data)

class GenerateQuestionsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, topic_id):
        topic = Topic.objects.get(id=topic_id)

        # If questions already exist, return them
        existing = Question.objects.filter(topic=topic)
        if existing.exists():
            serializer = QuestionSerializer(existing, many=True)
            return Response(serializer.data)

        ai_text = ollama_generate_questions(topic.title, count=5)
        parsed = parse_questions(ai_text)

        questions = []
        for q in parsed:
            obj = Question.objects.create(topic=topic, **q)
            questions.append(obj)

        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)


class GetQuestionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, topic_id):
        questions = Question.objects.filter(topic_id=topic_id)
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

class SubmitAnswersView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, topic_id):
        student = request.user
        answers = request.data.get("answers")  
        # Expected format:
        # [
        #   {"question_id": 1, "selected_option": "A"},
        #   {"question_id": 2, "selected_option": "C"}
        # ]

        questions = Question.objects.filter(topic_id=topic_id)
        total = questions.count()
        score = 0

        for ans in answers:
            q = Question.objects.get(id=ans["question_id"])
            selected = ans["selected_option"]

            is_correct = selected == q.correct_option
            if is_correct:
                score += 1

            StudentAnswer.objects.create(
                student=student,
                question=q,
                selected_option=selected,
                is_correct=is_correct
            )

        status = "complete" if score >= (total * 0.6) else "incomplete"

        progress, created = StudentProgress.objects.update_or_create(
            student=student,
            topic_id=topic_id,
            defaults={
                "score": score,
                "total_questions": total,
                "status": status
            }
        )

        serializer = StudentProgressSerializer(progress)
        return Response(serializer.data)
