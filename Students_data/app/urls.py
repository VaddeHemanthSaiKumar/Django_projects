from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('display/', views.display, name='display'),
    path('single/<int:id>/', views.single, name='single'),
    path('update/<int:b>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
]