from rest_framework import viewsets

#Import all models
from .models import (
    Document,
    Product,
    Architecture,
    ArchitectureTag,
    ArchitectureDocument,
    Tag,
    Priority,
    Requirement,
    RequirementPriority,
    RequirementPriorityTag,
    ProductTag,
    Productdocument,
)

#Import all serializers
from .serializers import (
    DocumentSerializer,
    ProductSerializer,
    ArchitectureSerializer,
    ArchitectureTagSerializer,
    RequirementSerializer,
    PrioritySerializer,
    RequirementPrioritySerializer,
    RequirementPriorityTagSerializer,
    ProductTagSerializer,
    ArchitectureDocumentSerializer,
    ProductdocumentSerializer
) 

from modulars.realtime import ViewModular

''' Alla views '''

class DocumentViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer


class ProductViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ArchitectureViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Architecture.objects.all()
    serializer_class = ArchitectureSerializer


class TagViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = Tag


class ArchitectureTagViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = ArchitectureTag.objects.all()
    serializer_class = ArchitectureTagSerializer


class RequirementViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer


class PriorityViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Priority.objects.all()
    serializer_class = PrioritySerializer


class RequirementPriorityViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = RequirementPriority.objects.all()
    serializer_class = RequirementPrioritySerializer

class RequirementPriorityTagViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = RequirementPriorityTag.objects.all()
    serializer_class = RequirementPriorityTagSerializer


class ProductTagViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = ProductTag.objects.all()
    serializer_class = ProductTagSerializer

class ProductdocumentViewSet(ViewModular, viewsets.ModelViewSet):
    queryset = Productdocument.objects.all()
    serializer_class = ProductdocumentSerializer


class ArchitectureDocument(ViewModular, viewsets.ModelViewSet):
    queryset = ArchitectureDocument.objects.all()
    serializer_class = ArchitectureDocumentSerializer
