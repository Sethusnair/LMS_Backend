from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Parent
from ai_teacher.models import StudentProgress
from .serializers import ParentProgressSerializer

class ParentDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        parent = Parent.objects.get(user=request.user)
        student = parent.student

        progress = StudentProgress.objects.filter(student=student)
        serializer = ParentProgressSerializer(progress, many=True)
        return Response(serializer.data)
