from django.urls import path

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from crd.models import Product, Tag, Requirement
from rest_framework import permissions


router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'requirements', RequirementViewSet, basename='requirement')
router.register(r'architectures', ArchitectureViewSet, basename='architecture')
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="CRD Management API",
        default_version='v1',
        description="API documentation for the CRD Management system",
    ),
    permission_classes=[permissions.AllowAny],
    public=True,

)

urlpatterns = [
    path('', include(router.urls)),

    # Manual endpoints for tags
    path('tags/',handle_tags),
    path('tags/<int:tag_id>/',handle_tag),

    # Manual endpoint for fetching requirements by product id
    path('products/<int:prod_id>/requirements/',get_requirement_from_prod),

    # Manual endpoint for fetching architectures by product id
    path('products/<int:prod_id>/architectures',get_architectures_by_product),

    # Manual endpoint for fetching documents by document name
    path('document/<str:doc_name>/',get_document),
    
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path(
        "redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
    
    ]
    

""" 
    # Products 
    path('products/',handle_products),
    
    # Tags
    path('tags/',handle_tags),
    path('tags/<int:tag_id>/',handle_tag),

    # Requirements
    path('requirements/',get_requirements),
    path('products/<int:prod_id>/requirement/',get_requirement_from_prod),

    # Architectures
    path('architectures/',get_architectures),
    path('architecture/<int:arch_id>/',get_architecture),
    path('product/<int:prod_id>/architectures',get_architectures_by_product),

    # Documents
    path('document/<str:doc_name>/',get_document), """