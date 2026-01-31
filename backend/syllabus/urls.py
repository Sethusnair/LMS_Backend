from django.urls import path
from .views import UploadSyllabusView, TopicListView

urlpatterns = [
    path('upload/', UploadSyllabusView.as_view()),
    path('topics/<int:syllabus_id>/', TopicListView.as_view()),
]
