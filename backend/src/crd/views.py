from rest_framework import viewsets
from django.views.decorators.csrf import csrf_exempt
import json

#Import all models
from .models import (
    Document,
    Product,
    Architecture,
    ArchitectureTag,
    ArchitectureDocument,
    RequirementPriorityDocument,
    Tag,
    Priority,
    Requirement,
    RequirementPriority,
    RequirementPriorityTag,
    ProductTag,
    RequirementProduct
)

#Import all serializers
from .serializers import *

from modulars.realtime import ViewModular
from django.http import JsonResponse
from django.db.models import F, Count
''' Alla views '''
""" 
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

 """

# views.py (add these to your existing views.py)
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Product, Architecture, RequirementPriority, RequirementProduct
from .serializers import ProductSerializer, RequirementSerializer, ArchitectureSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    
    def get_queryset(self):

        return Product.objects.all().prefetch_related('producttag_set__tag')  # Fetch tags related to products from ProductTag table
    
    # Function responsible for endpoint /api/products/ (listing all products)
    def list(self, request):

        all_products = self.get_queryset()
        result = []
        for product in all_products:
            tag_ids = [pt.tag.id for pt in product.producttag_set.all()] 
            result.append({
                'id': product.id,
                'name': product.name,
                'tagIds': tag_ids 
            })
        return Response(result)
    
    # Function responsible for endpoint /api/products/{id}/
    def retrieve(self, request, pk=None):
        # GET single product
        try:
            product = Product.objects.prefetch_related('producttag_set__tag').get(pk=pk)
            tag_ids = [pt.tag.id for pt in product.producttag_set.all()]
            return Response({
                'id': product.id,
                'name': product.name,
                'tagIds': tag_ids
            })
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=404)
    
    # Function responsible for creating a new product
    def create(self, request):

        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        
        # Build response with YOUR format
        tags_list = [pt.tag.id for pt in product.producttag_set.all()]
        return Response({
            'success': True,
            'id': product.id,
            'name': product.name,
            'tagIds': tags_list if tags_list else None
        }, status=201)
    
    # Function responsible for updating a product
    def update(self, request, pk=None):
        
        # UNFINISHED AND UNTESTED
        # TODO : Update has to return the same structure as create/list/retrieve 
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=404)
        
        serializer = self.get_serializer(product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        
        return Response({
            'success': True,
            'id': product.id,
            'name': product.name,
            'description': product.description
        }, status=200)


class RequirementViewSet(viewsets.ModelViewSet):
    serializer_class = RequirementSerializer
    
    def get_queryset(self):
        queryset = RequirementProduct.objects.select_related(
            'product',
            'requirement__priority',
            'requirement__architecture'
        ).prefetch_related(
            'requirement__requirementproduct_set__product',
            'requirement__requirementprioritytag_set__tag'
        )
        
        # Support filtering by product
        prod_id = self.request.query_params.get('product')
        if prod_id:
            queryset = queryset.filter(product_id=prod_id)

        
        return queryset
    
    def list(self, request):

        requirements = self.get_queryset()
        result = []
        for req_product in requirements:
            result.append({
                'id': req_product.requirement.id,
                'groupId': req_product.group_id,
                'importance': req_product.requirement.priority.name,
                'title': req_product.requirement.title,
                'description': req_product.requirement.description,
                'attachments': req_product.requirement.architecture.name if req_product.requirement.architecture else None,
                'tags': [tag.tag.name for tag in req_product.requirement.requirementprioritytag_set.all()],
                'productIds': [rp.product.id for rp in req_product.requirement.requirementproduct_set.all()],
            })
        return Response(result)
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        requirement = serializer.save()
        
        # Build response
        return Response({
            'success': True,
            'id': requirement.id,
            'importance': requirement.priority.name,
            'title': requirement.title,
            'description': requirement.description,
            'architecture': requirement.architecture.pk if requirement.architecture else None,
            'products': request.data.get('products', []),
            'tags': request.data.get('tags', [])
        }, status=201)
    
    def update(self, request, pk=None):
        # UNFINISHED 
        # TODO : Update has to return the same structure as create/list/retrieve & Change in the right tables

        try:
            requirement = RequirementPriority.objects.get(pk=pk)
        except RequirementPriority.DoesNotExist:
            return Response({'error': 'Requirement not found'}, status=404)
        
        serializer = self.get_serializer(requirement, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        requirement = serializer.save()
        
        return Response({
            'success': True,
            'id': requirement.id,
            'importance': requirement.priority.name,
            'title': requirement.title,
            'description': requirement.description
        }, status=200)


class ArchitectureViewSet(viewsets.ModelViewSet):
    serializer_class = ArchitectureSerializer
    
    def get_queryset(self):
        # YOUR EXACT QUERY
        return Architecture.objects.all().prefetch_related(
            'architecturetag_set__tag',
            'architecturedocument_set__document',
            'requirementpriority_set', 
            'requirementpriority_set__requirementproduct_set__product'
        )
    
    # Function responsible for endpoint /api/architectures/
    def list(self, request):
        all_architectures = self.get_queryset()
        result_list = []
        
        for architecture in all_architectures:
            tags_ids = [at.tag.id for at in architecture.architecturetag_set.all()]
            attachments = [ad.document.name for ad in architecture.architecturedocument_set.all()]
            
            # Requirements and Products
            requirement_ids = set()
            product_ids = set()

            for req_priority in architecture.requirementpriority_set.all():
                requirement_ids.add(req_priority.id)
                for req_prod in req_priority.requirementproduct_set.all():
                    product_ids.add(req_prod.product.id)

            architecture_data = {
                'id': architecture.id,
                'importance': "ARCHITECTURE",
                'title': architecture.name,
                'description': architecture.description,
                'tagsIds': list(tags_ids),
                'attachments': attachments if attachments else None,
                'productIds': list(product_ids),
                'requirementIds': list(requirement_ids),
            }
            
            result_list.append(architecture_data)

        return Response(result_list)
    
    # Function responsible for endpoint /api/architectures/{id}/
    def retrieve(self, request, pk=None):
        try:
            architecture = self.get_queryset().get(pk=pk)
            tags_ids = [at.tag.id for at in architecture.architecturetag_set.all()]
            attachments = [ad.document.name for ad in architecture.architecturedocument_set.all()]
            
            requirement_ids = set()
            product_ids = set()
            for req_priority in architecture.requirementpriority_set.all():
                requirement_ids.add(req_priority.id)
                for req_prod in req_priority.requirementproduct_set.all():
                    product_ids.add(req_prod.product.id)
            
            return Response({
                'id': architecture.id,
                'importance': "ARCHITECTURE",
                'title': architecture.name,
                'description': architecture.description,
                'tagsIds': list(tags_ids),
                'attachments': attachments if attachments else None,
                'productIds': list(product_ids),
                'requirementIds': list(requirement_ids),
            })
        except Architecture.DoesNotExist:
            return Response({'error': 'Architecture not found'}, status=404)
    
    # Function responsible for creating a new architecture
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        architecture = serializer.save()
        
        architecture = self.get_queryset()
        tags_ids = [at.tag.id for at in architecture.architecturetag_set.all()]
        attachments = [ad.document.name for ad in architecture.architecturedocument_set.all()]

        # Build response structure
        return Response({
            'success': True, 
            'id': architecture.id, 
            'name': architecture.name, 
            'description': architecture.description,
            'tags': request.data.get('tags', []),
            'attachments': request.data.get('attachments', []),          # TODO: Right now this returnes a list of ID of the documents but should be names
            'requirementIds': request.data.get('requirementIds', [])
        }, status=201)
    
    # Function responsible for updating an architecture
    def update(self, request, pk=None):
        # UPDATE IS NOT DONE YET
        # TODO : Update has to return the same structure as create/list/retrieve
        try:
            architecture = Architecture.objects.get(pk=pk)
        except Architecture.DoesNotExist:
            return Response({'error': 'Architecture not found'}, status=404)
        
        serializer = self.get_serializer(architecture, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        architecture = serializer.save()
        
        return Response({
            'success': True,
            'id': architecture.id,
            'name': architecture.name,
            'description': architecture.description
        }, status=200)


"""
docker exec -it crd-hantering-backend-1 uv run python /app/src/manage.py shell

from django.contrib.auth.models import User

# Make super user
User.objects.create_superuser('admin', 'admin@example.com', 'password123')


# Access db thourgh docker
docker exec -it crd-hantering-db-1 psql -U admin CRD

"""