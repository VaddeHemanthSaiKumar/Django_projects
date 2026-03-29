from django.urls import path
from . import views

urlpatterns = [
    path('', views.student),
    path('1', views.employee),
]