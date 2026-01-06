"""HTTP URL routing for the CRD API endpoints.

Registers REST API viewsets for Tag, Product, and Requirement models
and provides API documentation endpoints (Swagger, ReDoc, OpenAPI schema).
"""

from django.urls import path, include
from rest_framework import routers
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from .views import *


# Auto-generate REST endpoints for ViewSets (CRUD operations)
router = routers.SimpleRouter()
router.register(r'tags', TagViewSet)
router.register(r'products', ProductViewSet)
router.register(r'requirements', RequirementViewSet)

urlpatterns = [
    # Include all auto-generated CRUD routes from router
    path('', include(router.urls)),

    # API schema and documentation endpoints
    path('schema/', SpectacularAPIView.as_view(), name='schema'), # OpenAPI 3.0 schema (JSON)
    path('schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),  # ReDoc documentation
    path('schema/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # Swagger UI for testing

    # Dev-endpoints (WARNING: comment these endpoints on production)
    path('populate/', populate_database, name='populate database'), # Dev-only endpoint for populating the database
    path('clear/', clear_database, name='clear database'), # Dev-only endpoint for clear database
]




