from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'documents', DocumentViewSet, basename='document')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'architectures', ArchitectureViewSet, basename='architecture')
router.register(r'tags', TagViewSet, basename='tag')
router.register(r'architecturetags', ArchitectureTagViewSet, basename='architecturetag')
router.register(r'requirements', RequirementViewSet, basename='requirement')
router.register(r'priorityViews', PriorityViewSet, basename='priorityView')
router.register(r'requirementprioritys', RequirementPriorityViewSet, basename='requirementpriority')
router.register(r'requirementprioritytags', RequirementPriorityTagViewSet, basename='requirementprioritytag')
router.register(r'producttags', ProductTagViewSet, basename='producttag')
router.register(r'RequirementPriorityDocuments', RequirementPriorityDocumentViewSet, basename='RequirementPriorityDocument')
router.register(r'architecturedocuments', ArchitectureDocument, basename='architecturedocument')

urlpatterns = [
    path('', include(router.urls))
]




