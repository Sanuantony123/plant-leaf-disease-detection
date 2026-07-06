
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('upload/', views.upload, name='upload'),
    path('contact/', views.contact, name='contact'),
    path('result/', views.result, name='result'),
    
]
