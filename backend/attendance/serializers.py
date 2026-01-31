from rest_framework import serializers
from .models import ClassSchedule, TeacherAttendance

class ClassScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassSchedule
        fields = "__all__"
        read_only_fields = ["teacher"]   # 👈 VERY IMPORTANT


class TeacherAttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherAttendance
        fields = "__all__"
        read_only_fields = ["teacher", "date", "marked_at"]
