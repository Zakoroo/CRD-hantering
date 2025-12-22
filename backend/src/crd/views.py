from django_filters import FilterSet, NumberFilter, CharFilter, BaseInFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from .models import *
from .serializers import *
from Mixins.realtime import RealtimeViewMixin


class TagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class ProductViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class NumberInFilter(BaseInFilter, NumberFilter):
    pass


class CharInFilter(BaseInFilter, CharFilter):
    pass


class RequirementFilter(FilterSet):
    tag = NumberInFilter(field_name='tags', lookup_expr='in')
    product = NumberInFilter(field_name='products', lookup_expr='in')
    architecture = NumberInFilter(field_name='parent', lookup_expr='in')
    importance = CharInFilter(field_name='importance', lookup_expr='in')

    class Meta:
        model = Requirement
        fields = ['importance']


class RequirementViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_class = RequirementFilter
