from rest_framework import viewsets
from .models import *
from .serializers import *
from Mixins.realtime import RealtimeViewMixin


class DocumentViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer


class ProductViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ArchitectureViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Architecture.objects.all()
    serializer_class = ArchitectureSerializer


class TagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class ArchitectureTagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = ArchitectureTag.objects.all()
    serializer_class = ArchitectureTagSerializer


class RequirementViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer


class PriorityViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Priority.objects.all()
    serializer_class = PrioritySerializer


class RequirementPriorityViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = RequirementPriority.objects.all()
    serializer_class = RequirementPrioritySerializer

class RequirementPriorityTagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = RequirementPriorityTag.objects.all()
    serializer_class = RequirementPriorityTagSerializer


class ProductTagViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = ProductTag.objects.all()
    serializer_class = ProductTagSerializer

class RequirementPriorityDocumentViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = RequirementPriorityDocument.objects.all()
    serializer_class = RequirementPriorityDocumentSerializer


class ArchitectureDocument(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = ArchitectureDocument.objects.all()
    serializer_class = ArchitectureDocumentSerializer
