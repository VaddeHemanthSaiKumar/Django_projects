from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name="home"),
    path('1',views.display,name="display"),
    path('single/<int:a>',views.single,name="single"),
    path('edit/<int:b>',views.edit,name='update'),
    path('del/<int:id>',views.delete,name="del")
]