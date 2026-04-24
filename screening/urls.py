from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('upload/', views.upload, name='upload'),
    path('results/', views.results_view, name='results'),
    path('logout/', views.logout_view, name='logout'),
]


