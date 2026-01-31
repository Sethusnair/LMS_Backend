from django.urls import path
from .views import GenerateLessonView, GetLessonView, GenerateQuestionsView, GetQuestionsView
from .views import SubmitAnswersView

urlpatterns = [
    path('generate-lesson/<int:topic_id>/', GenerateLessonView.as_view()),
    path('lesson/<int:topic_id>/', GetLessonView.as_view()),

    path('generate-questions/<int:topic_id>/', GenerateQuestionsView.as_view()),
    path('questions/<int:topic_id>/', GetQuestionsView.as_view()),
    path('submit-answers/<int:topic_id>/', SubmitAnswersView.as_view()),
]
