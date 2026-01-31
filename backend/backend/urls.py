from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('accounts.urls')),
    path('api/syllabus/', include('syllabus.urls')),
    path('api/ai/', include('ai_teacher.urls')),
    path("api/parents/", include("parents.urls")),
    path("api/attendance/", include("attendance.urls")),
    path("api/students/", include("students.urls")),

]