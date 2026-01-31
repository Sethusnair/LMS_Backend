from django.utils.timezone import now
from .models import ClassSchedule, TeacherAttendance

def check_missed_classes():
    today = now().date()
    current_time = now().time()
    weekday = now().strftime("%A")  # Monday, Tuesday...

    schedules = ClassSchedule.objects.filter(day_of_week=weekday)

    for schedule in schedules:
        # If class time is over
        if current_time > schedule.end_time:
            attendance, created = TeacherAttendance.objects.get_or_create(
                teacher=schedule.teacher,
                date=today,
                schedule=schedule,
            )

            if not attendance.is_taken:
                attendance.status = "missed"
                attendance.save()
