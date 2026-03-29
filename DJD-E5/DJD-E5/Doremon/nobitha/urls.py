from django.urls import path 
from . import views

urlpatterns = [
    path('',views.index , name = "home"),
    path('b',views.nobitha,name = "nobitha"),
    path('c',views.shizuka , name= "shizuka"),
    path('d',views.suneo , name = "suneo"),
    path('e',views.gian , name = "gian"),
    path('f',views.dekisugi , name = "dekisugi"),
]