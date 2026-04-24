from django.urls import path
from .views import ResumeScreeningAPIView

urlpatterns = [
    path('screen/', ResumeScreeningAPIView.as_view(), name='resume-screening'),
]
