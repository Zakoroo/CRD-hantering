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
) 

from modulars.realtime import ViewModular
from django.http import JsonResponse
from django.db.models import F, Count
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


class ArchitectureDocument(ViewModular, viewsets.ModelViewSet):
    queryset = ArchitectureDocument.objects.all()
    serializer_class = ArchitectureDocumentSerializer


# http://localhost:8000/api/products/
def get_products(request):
    all_products = Product.objects.all().values(
        'id',
        'name',
    ).annotate(
        count=Count('producttag'))
    

    return JsonResponse(list(all_products), safe=False)

# http://localhost:8000/api/tags/ 
def get_tags(request):
    all_tags = Tag.objects.all().values(
        'id',
        'color',
    ).annotate(
        label=F('producttag')
    )
    
    return JsonResponse(list(all_tags), safe=False)


# http://localhost:8000/api/requirements/
def get_requirements(request):
    """
    id: 103,
    groupId: 1003, // Product id ref
    importance: "ARCHITECTURE", // 
    title: "Payments processing architecture",
    description:
      "Dedicated payments domain with idempotent APIs and compensating actions.",
    tags: "Payments, Backend, Compliance, API",
    attachments: null,
    productIds: [1, 2, 3, 19, 13],
    """

    # Fetch all the requirements simple data
    simple_requirements = RequirementPriority.objects.all().annotate(
        groupId=F('requirement__product__id'),
        importance=F('priority__name'),
        attachments=F('architecture__name')
    ).values(
        'id',
        'title',
        'description',
        'groupId',
        'importance',
        'attachments',
    )
    
    # Create base dictionary
    requirements_dict = {}
    for row in simple_requirements:
        req_id = row['id']
        requirements_dict[req_id] = {
            'id': req_id,
            'groupId': row['groupId'],
            'importance': row['importance'],
            'title': row['title'],
            'description': row['description'],
            'tags': [],
            'attachments': row['attachments'],
            'productIds': [],
        }

    # Fetch tags for requirements
    tags = RequirementPriorityTag.objects.filter(
        requirementPriority__in=requirements_dict.keys()
    ).annotate(
        requirementPriorityId=F('requirementPriority__id'),
        tagName=F('tag__name'),
    ).values(
        'requirementPriorityId',
        'tagName',
    )

    # Adds tags to the corresponding requirement in the dictionary
    for tag in tags:
        req_id = tag['requirementPriorityId']
        requirements_dict[req_id]['tags'].append(tag['tagName'])


    return JsonResponse(list(requirements_dict.values()), safe=False)

"""
docker exec -it crd-hantering-backend-1 uv run python /app/src/manage.py shell

from django.contrib.auth.models import User

# Make super user
User.objects.create_superuser('admin', 'admin@example.com', 'password123')

"""