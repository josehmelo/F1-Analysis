from django.urls import path
from . import views

#urls do core

urlpatterns = [
    path('', views.home,name='home'),
]