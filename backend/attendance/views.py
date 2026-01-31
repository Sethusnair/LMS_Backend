from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils.timezone import now
from .models import ClassSchedule, TeacherAttendance
from .serializers import ClassScheduleSerializer, TeacherAttendanceSerializer

from rest_framework.permissions import BasePermission

class IsTeacher(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "teacher"

# Teacher creates class schedule
class CreateScheduleView(APIView):
    permission_classes = [IsAuthenticated, IsTeacher]

    def post(self, request):
        serializer = ClassScheduleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(teacher=request.user)  # 👈 auto assign teacher
            return Response(serializer.data)
        return Response(serializer.errors, status=400)



# Teacher marks class as taken
class MarkAttendanceView(APIView):
    permission_classes = [IsAuthenticated, IsTeacher]

    def post(self, request, schedule_id):
        today = now().date()
        schedule = ClassSchedule.objects.get(id=schedule_id)

        attendance, created = TeacherAttendance.objects.get_or_create(
            teacher=request.user,
            date=today,
            schedule=schedule,
        )

        attendance.is_taken = True
        attendance.save()

        serializer = TeacherAttendanceSerializer(attendance)
        return Response(serializer.data)


# Get teacher's attendance report
class TeacherAttendanceReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TeacherAttendance.objects.filter(teacher=request.user)
        serializer = TeacherAttendanceSerializer(records, many=True)
        return Response(serializer.data)

class MissedClassesView(APIView):
    permission_classes = [IsAuthenticated, IsTeacher]

    def get(self, request):
        records = TeacherAttendance.objects.filter(
            teacher=request.user,
            status="missed"
        )
        serializer = TeacherAttendanceSerializer(records, many=True)
        return Response(serializer.data)
