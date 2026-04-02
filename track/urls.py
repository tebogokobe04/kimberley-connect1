from django.urls import path
from . import views

urlpatterns = [
    path('track/', views.track_page, name='track_page'),
]