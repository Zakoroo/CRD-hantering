from django.urls import path, include
from rest_framework import routers
from .views import *


router = routers.SimpleRouter()
router.register(r'tags', TagViewSet)
router.register(r'products', ProductViewSet)
router.register(r'requirements', RequirementViewSet)

urlpatterns = [
    path('', include(router.urls)),
]




