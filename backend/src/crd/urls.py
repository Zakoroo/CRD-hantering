from django.urls import path

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from crd.models import Product, Tag, Requirement
urlpatterns = [
    path('products/',get_products),
    path('tags/',get_tags),
    path('requirements/',get_requirements),
    path('requirement/<int:prod_id>/',get_requirement),
    path('architectures/',get_architectures),
    path('architecture/<int:arch_id>/',get_architecture),
    path('architectures/product/<int:prod_id>/',get_architectures_by_product),
    path('document/<int:doc_id>/',get_document),
    
    path('post_tag/',post_tag),
    path('post_product/', post_product),
    path('post_requirement/',post_requirement),

]
    