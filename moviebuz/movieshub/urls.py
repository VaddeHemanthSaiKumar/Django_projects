from django.urls import path
from . import views

urlpatterns=[
    path('salaar',views.salaar),
    path('aakasam_nee_haddura',views.aakasam_nee_haddura),
    path('Adipurush',views.Adipurush),
    path('Baahubali',views.baahubali),
]