"""REST API ViewSets for CRD entities.

Defines CRUD endpoints for Tag, Product, and Requirement models with filtering,
real-time updates via WebSockets, and proper serialization.
"""

from django_filters import FilterSet, NumberFilter, CharFilter, BaseInFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from .models import *
from .serializers import *
from Mixins.realtime import RealtimeViewMixin


class TagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    """CRUD API for tags with real-time updates.
    
    Supports GET (list/detail), POST (create), PUT (update), PATCH (partial update),
    and DELETE operations. Changes are broadcast to WebSocket clients.
    """
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class ProductViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    """CRUD API for products with real-time updates.
    
    Supports GET (list/detail), POST (create), PUT (update), PATCH (partial update),
    and DELETE operations. Changes are broadcast to WebSocket clients.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class NumberInFilter(BaseInFilter, NumberFilter):
    """Filter for multiple numeric IDs in a single query (comma-separated).
    
    Example: ?tag=1,2,3 filters for requirements with tag IDs 1, 2, or 3.
    """
    pass


class CharInFilter(BaseInFilter, CharFilter):
    """Filter for multiple string values in a single query (comma-separated).
    
    Example: ?importance=MUST,SHOULD filters for MUST or SHOULD importance levels.
    """
    pass


class RequirementFilter(FilterSet):
    """Custom filters for querying requirements by multiple attributes.
    
    Supports filtering by:
    - tag: Multiple tag IDs (comma-separated)
    - product: Multiple product IDs (comma-separated)
    - architecture: Parent requirement ID (for hierarchical filtering)
    - importance: Multiple priority levels (comma-separated, e.g., MUST,SHOULD)
    """
    # Filter by one or more tags
    tag = NumberInFilter(field_name='tags', lookup_expr='in')
    
    # Filter by one or more products
    product = NumberInFilter(field_name='products', lookup_expr='in')
    
    # Filter by parent architecture
    architecture = NumberInFilter(field_name='parent', lookup_expr='in')
    
    # Filter by one or more importance levels
    importance = CharInFilter(field_name='importance', lookup_expr='in')

    class Meta:
        model = Requirement
        fields = ['importance']


class RequirementViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    """CRUD API for requirements with real-time updates and advanced filtering.
    
    Supports GET (list/detail), POST (create), PUT (update), PATCH (partial update),
    and DELETE operations. Includes filtering by tags, products, architecture, and
    importance level. Changes are broadcast to WebSocket clients.
    
    Query Examples:
        GET /requirements/ - List all requirements
        GET /requirements/?tag=1,2 - Filter by tags 1 or 2
        GET /requirements/?importance=MUST,SHOULD - Filter by priority
        GET /requirements/?architecture=5 - Filter by parent architecture ID
    """
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_class = RequirementFilter
