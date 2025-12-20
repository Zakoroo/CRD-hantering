from django.urls import path

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from crd.models import Product, Tag, Requirement

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'requirements', RequirementViewSet, basename='requirement')
router.register(r'architectures', ArchitectureViewSet, basename='architecture')


urlpatterns = [
    path('', include(router.urls))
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