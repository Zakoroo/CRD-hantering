from django.urls import path
from .views import get_tag


urlpatterns = [
    path('tags/', get_tag, name='get_tag')
]