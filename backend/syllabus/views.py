from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Syllabus, Topic
from .serializers import SyllabusSerializer, TopicSerializer
from ai_teacher.services import generate_topics_from_syllabus

class UploadSyllabusView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SyllabusSerializer(data=request.data)
        if serializer.is_valid():
            syllabus = serializer.save(teacher=request.user)

            topics = generate_topics_from_syllabus(syllabus.raw_text)

            for i, title in enumerate(topics):
                Topic.objects.create(
                    syllabus=syllabus,
                    title=title,
                    order=i+1
                )

            return Response({
                "message": "Syllabus uploaded and topics generated",
                "syllabus_id": syllabus.id,
                "topics": topics
            })

        return Response(serializer.errors, status=400)


class TopicListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, syllabus_id):
        topics = Topic.objects.filter(syllabus_id=syllabus_id).order_by("order")
        serializer = TopicSerializer(topics, many=True)
        return Response(serializer.data)
