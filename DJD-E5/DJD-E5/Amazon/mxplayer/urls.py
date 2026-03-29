from django.urls import path
from . import views

urlpatterns = [
    path('a',views.mxhome),
    path('b',views.new)
]