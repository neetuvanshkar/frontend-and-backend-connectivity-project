from django.urls import path
from .import views

urlpatterns = [
    path('', views.form_page),
    path('submit/', views.form_submit),
]