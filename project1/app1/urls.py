from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = "name"),
    path('name/', views.PrintMyName, name="myname"),
    path('age/', views.PrintMyAge, name = "age"),
    path('vote/<int:age>/', views.EligibleForVote, name="abc"),
]