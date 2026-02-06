from django.urls import path
from . import views

urlpatterns = [
    path('log/', views.log_workout, name='log_workout'),
    path('', views.dashboard, name='dashboard'), # The main landing page
]