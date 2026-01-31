from django.urls import path
from .views import CreateScheduleView, MarkAttendanceView, MissedClassesView, TeacherAttendanceReportView

urlpatterns = [
    path("schedule/create/", CreateScheduleView.as_view()),
    path("mark/<int:schedule_id>/", MarkAttendanceView.as_view()),
    path("report/", TeacherAttendanceReportView.as_view()),
    path("missed/", MissedClassesView.as_view()),

]
