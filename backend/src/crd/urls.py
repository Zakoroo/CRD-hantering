from django.urls import path

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from crd.models import Product, Tag, Requirement
urlpatterns = [
    path('products/',get_products),
    path('tags/',get_tags),
    path('requirements/',get_requirements),
]
    