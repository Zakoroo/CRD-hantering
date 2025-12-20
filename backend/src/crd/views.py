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

        return Product.objects.all().prefetch_related('producttag_set__tag')
    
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
        # YOUR EXACT QUERY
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
                'groupId': req_product.product.id,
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
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        architecture = serializer.save()
        
        return Response({
            'success': True, 
            'id': architecture.id, 
            'name': architecture.name, 
            'description': architecture.description,
            'tags': request.data.get('tags', []),
            'documents': request.data.get('documents', []),
            'requirementIds': request.data.get('requirementIds', [])
        }, status=201)
    
    def update(self, request, pk=None):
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



########### PRODUCT #################
# http://localhost:8000/api/products/
@csrf_exempt
def handle_products(request):
    
    if request.method == 'GET':
        all_products = Product.objects.all().prefetch_related(
            'producttag_set__tag'
        )
        
        result = []
        for product in all_products:
            tag_ids = [pt.tag.id for pt in product.producttag_set.all()]

            result.append({
                'id': product.id,
                'name': product.name,
                'tagIds': tag_ids 
            })
        
        return JsonResponse(result, safe=False)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            name = data.get('name')
            description = data.get('description')
            requirements = data.get('requirements')

            tag_ids = data.get('tags')  # List like ["1,2,3"]
            
            if not name:
                return JsonResponse({'error': 'Name is required'}, status=400)
            
            # Create product
            product = Product.objects.create(
                name=name,
                description=description if description else None
            )
            
            # Handle tags if given
            if tag_ids:
                tag_id_list = [tid.strip() for tid in tag_ids.split(',')]
                for tag_id in tag_id_list:
                    try:
                        tag = Tag.objects.get(id=tag_id)
                        ProductTag.objects.create(product=product, tag=tag)
                    except Tag.DoesNotExist:
                        pass  # Skip invalid tag IDs
            if requirements:
                for requirement_id in requirements:
                    try:
                        requirement = RequirementPriority.objects.get(id=requirement_id)
                        RequirementProduct.objects.create(product=product, requirement=requirement)
                    except RequirementPriority.DoesNotExist:
                        pass  # Skip invalid requirement IDs
            
            # Gather tags for response
            tags_list = []
            for pt in product.producttag_set.all():
                tags_list.append(pt.tag.id)

            # Construct response
            return JsonResponse({
                'success': True,
                'id': product.id,
                'name': product.name,
                'tagIds': tags_list if tags_list else None
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body.decode('utf-8'))
            product_id = data.get('id')
            name = data.get('name')
            description = data.get('description')

            if not product_id:
                return JsonResponse({'error': 'Product ID is required'}, status=400)
            
            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return JsonResponse({'error': 'Product not found'}, status=404)
            
            if name:
                product.name = name
            if description is not None:
                product.description = description
            
            product.save()
            
            return JsonResponse({
                'success': True,
                'id': product.id,
                'name': product.name,
                'description': product.description
            }, status=200)
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)


    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)


########### TAGS ####################
# http://localhost:8000/api/tags/ 
@csrf_exempt
def handle_tags(request):
    # GET all tags
    if request.method == 'GET':
        all_tags = Tag.objects.all().values(
            'id',
            'color',
        ).annotate(
            label=F('name')
        )
        
        return JsonResponse(list(all_tags), safe=False)
    
    # POST a new tag
    elif request.method == 'POST':
        try:
            # Get data from request
            data = json.loads(request.body.decode('utf-8'))

            name = data.get('name')
            color = data.get('color')
            product_id = data.get('product')
            requirement_id = data.get('requirement')
            
            if not name:
                return JsonResponse({'error': 'Name is required'}, status=400)
            
            # Create Tag
            tag = Tag.objects.create(name=name, color=color)
            
            if product_id:
                try:
                    product = Product.objects.get(id=product_id)
                    ProductTag.objects.create(product=product, tag=tag)
                except Product.DoesNotExist:
                    return JsonResponse({'error': 'Product not found'}, status=404)
            
            if requirement_id:
                try:
                    requirement = Requirement.objects.get(id=requirement_id)
                    RequirementPriorityTag.objects.create(requirement=requirement, tag=tag)
                except Requirement.DoesNotExist:
                    return JsonResponse({'error': 'Requirement not found'}, status=404)
            
            return JsonResponse({'label': tag.name, 'id': tag.id, 'color': tag.color}, status=201)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    else:    
        return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def handle_tag(request, tag_id):
    if request.method == 'DELETE':
        try:
            tag = Tag.objects.get(id=tag_id)
            tag.delete()
            return JsonResponse({'success': True}, status=200)
        except Tag.DoesNotExist:
            return JsonResponse({'error': 'Tag not found'}, status=404)
    return JsonResponse({'error': 'Method not allowed'}, status=405)
# http://localhost:8000/api/requirements/


################ REQUIREMENTS #################
@csrf_exempt
def get_requirements(request):
    # Fetch all requirements
    if request.method == 'GET':
        # Prefetch related data
        requirements = RequirementProduct.objects.select_related(
            'product',
            'requirement__priority',
            'requirement__architecture'
        ).prefetch_related(
            'requirement__requirementproduct_set__product',
            'requirement__requirementprioritytag_set__tag'
        )
        
        result = []
        for req_product in requirements:
            result.append({
                'id': req_product.requirement.id,
                'groupId': req_product.product.id,
                'importance': req_product.requirement.priority.name,
                'title': req_product.requirement.title,
                'description': req_product.requirement.description,
                'attachments': req_product.requirement.architecture.name if req_product.requirement.architecture else None,
                'tags': [tag.tag.name for tag in req_product.requirement.requirementprioritytag_set.all()],
                'productIds': [rp.product.id for rp in req_product.requirement.requirementproduct_set.all()],
            })
        
        return JsonResponse(result, safe=False)
    
    # Post a new requirement
    elif request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            importance = data.get('importance')
            title = data.get('title', 'untitled')
            description = data.get('description')
            architecture_id = data.get('architecture')
            product_ids = data.get('products')
            tag_ids = data.get('tags')

            importance_validation = ['must', 'should', 'could']

            # TODO: Must dependency logic
            # Validate required fields
            if not importance:
                return JsonResponse({'error': 'Importance is required'}, status=400)
            
            if importance.lower() not in importance_validation:
                return JsonResponse({'error': 'Invalid importance value'}, status=400)
            try:

                importance = importance.lower()
                importance = Priority.objects.get(name=importance)
                
            except Priority.DoesNotExist:
                return JsonResponse({'error': 'Importance not found'}, status=404)

            # Handle optional architecture
            architecture = None
            if architecture_id:
                try:
                    architecture = Architecture.objects.get(id=architecture_id)
                except Architecture.DoesNotExist:
                    return JsonResponse({'error': 'Architecture not found'}, status=404)
            
            # Create the requirement
            requirement = RequirementPriority.objects.create(
                priority=importance,
                title=title,
                description=description if description else None,
                architecture=architecture
            )
            
            # Handle products if provided
            if product_ids:
                #product_id_list = [pid.strip() for pid in product_ids.split(',')]
                for product_id in product_ids:
                    try:
                        product = Product.objects.get(id=product_id)
                        RequirementProduct.objects.create(
                            product=product,
                            requirement=requirement
                        )
                    except Product.DoesNotExist:
                        pass
            
            # Handle tags if provided
            if tag_ids:
                #tag_id_list = [tid.strip() for tid in tag_ids.split(',')]
                for tag_id in tag_ids:
                    try:
                        tag = Tag.objects.get(id=tag_id)
                        RequirementPriorityTag.objects.create(
                            tag=tag,
                            requirementPriority=requirement
                        )
                    except Tag.DoesNotExist:
                        pass
            
            return JsonResponse({
                'success': True,
                'id': requirement.id,
                'importance': importance.name,
                'title': requirement.title,
                'description': requirement.description,
                'architecture': requirement.architecture.pk if requirement.architecture else None,
                'products': product_ids,
                'tags': tag_ids
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    elif request.method == 'PUT':
        try:
            data = json.loads(request.body.decode('utf-8'))
            requirement_id = data.get('id')
            importance = data.get('importance')
            title = data.get('title')
            description = data.get('description')

            if not requirement_id:
                return JsonResponse({'error': 'Requirement ID is required'}, status=400)
            
            try:
                requirement = RequirementPriority.objects.get(id=requirement_id)
            except RequirementPriority.DoesNotExist:
                return JsonResponse({'error': 'Requirement not found'}, status=404)
            
            if importance:
                try:
                    priority = Priority.objects.get(name=importance.lower())
                    requirement.priority = priority
                except Priority.DoesNotExist:
                    return JsonResponse({'error': 'Importance not found'}, status=404)
            
            if title:
                requirement.title = title
            if description is not None:
                requirement.description = description
            
            requirement.save()
            
            return JsonResponse({
                'success': True,
                'id': requirement.id,
                'importance': requirement.priority.name,
                'title': requirement.title,
                'description': requirement.description
            }, status=200)
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)

# http://localhost:8000/api/requirement/{prod_id}/
def get_requirement_from_prod(request, prod_id):
    # Filter Req by product ID in the URL

    requirements = RequirementProduct.objects.filter(product_id=prod_id).select_related(
        'product',
        'requirement__priority',
        'requirement__architecture'
    ).prefetch_related(
        'requirement__requirementproduct_set__product',
        'requirement__requirementprioritytag_set__tag'
    )
    
    result = []
    for req_product in requirements:
        result.append({
            'id': req_product.requirement.id,
            'groupId': req_product.product.id,
            'importance': req_product.requirement.priority.name if req_product.requirement.priority else None,
            'title': req_product.requirement.title,
            'description': req_product.requirement.description,
            'attachments': req_product.requirement.architecture.name if req_product.requirement.architecture else None,
            'tags': [tag.tag.name for tag in req_product.requirement.requirementprioritytag_set.all()],
            'productIds': [rp.product.id for rp in req_product.requirement.requirementproduct_set.all()],
        })
    
    return JsonResponse(result, safe=False)


########### ARCHITECTURES ################

# http://localhost:8000/api/architectures/
@csrf_exempt
def get_architectures(request):

    if request.method == 'GET':
        all_architectures = Architecture.objects.all().prefetch_related(
            'architecturetag_set__tag',
            'architecturedocument_set__document',
            'requirementpriority_set', 
            'requirementpriority_set__requirementproduct_set__product'
        )
        result_list = []
        
        for architecture in all_architectures:
            tags_ids = [
                at.tag.id 
                for at in architecture.architecturetag_set.all()
            ]

            attachments = [
                ad.document.name 
                for ad in architecture.architecturedocument_set.all()
            ]
            
            # Requirements and Products (Complex traversal loop)
            requirement_ids = set()
            product_ids = set()

            for req_priority in architecture.requirementpriority_set.all():
                requirement_ids.add(req_priority.id)

                # Loop through the products linked to that specific requirement
                for req_prod in req_priority.requirementproduct_set.all():
                    product_ids.add(req_prod.product.id)

            # Build Final Object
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

        return JsonResponse(result_list, safe=False)
    
    # Create a new Architecture
    elif request.method == 'POST':

        try:
            data = json.loads(request.body.decode('utf-8'))
            name = data.get('name')
            description = data.get('description')
            tag_ids = data.get('tags')
            document_ids = data.get('documents')
            requirement_ids = data.get('requirementIds')

            if not name:
                return JsonResponse({'error': 'Name is required'}, status=400)
            
            # Create Architecture
            architecture = Architecture.objects.create(
                name=name,
                description=description if description else None
            )
            
            # Handle tags
            if tag_ids:
                for tag_id in tag_ids:
                    try:
                        tag = Tag.objects.get(id=tag_id)
                        ArchitectureTag.objects.create(architecture=architecture, tag=tag)
                    except Tag.DoesNotExist:
                        pass
            
            # Handle documents
            if document_ids:
                for doc_id in document_ids:
                    try:
                        document = Document.objects.get(id=doc_id)
                        ArchitectureDocument.objects.create(architecture=architecture, document=document)
                    except Document.DoesNotExist:
                        pass
            
            # Handle requirement
            if requirement_ids:
                for req_id in requirement_ids:
                    try:
                        requirement = RequirementPriority.objects.get(id=req_id)
                        requirement.architecture = architecture
                        requirement.save()
                    except RequirementPriority.DoesNotExist:
                        return JsonResponse({'error': 'Requirement not found'}, status=404)
                
            return JsonResponse(
                                {'success': True, 
                                'id': architecture.id, 
                                'name': name, 
                                'description': description,
                                'tags': tag_ids,
                                'documents': document_ids, "requirementIds": requirement_ids}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body.decode('utf-8'))
            architecture_id = data.get('id')
            name = data.get('name')
            description = data.get('description')

            if not architecture_id:
                return JsonResponse({'error': 'Architecture ID is required'}, status=400)
            
            try:
                architecture = Architecture.objects.get(id=architecture_id)
            except Architecture.DoesNotExist:
                return JsonResponse({'error': 'Architecture not found'}, status=404)
            
            if name:
                architecture.name = name
            if description is not None:
                architecture.description = description
            
            architecture.save()
            
            return JsonResponse({
                'success': True,
                'id': architecture.id,
                'name': architecture.name,
                'description': architecture.description
            }, status=200)
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)

# http://localhost:8000/api/architecture/{arch_id}/
@csrf_exempt
def get_architecture(request, arch_id):
    """expected format
    
        {
    id: 119,
    importance: "ARCHITECTURE",
    title: "Search architecture",
    description:
        "Central search service with indexing, relevance tuning and access control.",
    tagsIds: [1, 4, 5],
    attachments: null,
    productIds: [28, 4, 3],
    requirementIds: [0, 1, 6]
    },

    """
    
    architecture = Architecture.objects.filter(id=arch_id).prefetch_related(
        'architecturetag_set__tag',
        'architecturedocument_set__document',
        'requirementpriority_set', 
        'requirementpriority_set__requirementproduct_set__product'
    ).first()

    if not architecture:
        return JsonResponse({"error": "Architecture not found"}, status=404)

    tags_ids = [
        at.tag.id 
        for at in architecture.architecturetag_set.all()
    ]
    
    attachments = [
        ad.document.name 
        for ad in architecture.architecturedocument_set.all()
    ]
    
    requirement_ids = set()
    product_ids = set()

    # Loop through the Requirements that link back to this Architecture
    for req_priority in architecture.requirementpriority_set.all():
        requirement_ids.add(req_priority.id) # Get the requirement ID

        for req_prod in req_priority.requirementproduct_set.all():
            product_ids.add(req_prod.product.id) # Get the product ID

    # 3. Build the Final JSON Response
    result = {
        'id': architecture.id,
        'importance': "ARCHITECTURE", # Hardcoded based on expected format
        'title': architecture.name,
        'description': architecture.description,
        'tagsIds': list(tags_ids),
        'attachments': attachments if attachments else None, # Return null if no documents
        'productIds': list(product_ids),
        'requirementIds': list(requirement_ids),
    }

    return JsonResponse(result, safe=False)


# http://localhost:8000/api/architectures/product/{prod_id}/
@csrf_exempt
def get_architectures_by_product(request, prod_id):
    architectures = Architecture.objects.filter(
        requirementpriority__requirementproduct__product_id=prod_id
    ).distinct().prefetch_related(
        'architecturetag_set__tag',
        'architecturedocument_set__document',
        'requirementpriority_set', 
        'requirementpriority_set__requirementproduct_set__product'
    )
    
    result_list = []
    
    for architecture in architectures:
        tags_ids = [
            at.tag.id 
            for at in architecture.architecturetag_set.all()
        ]

        attachments = [
            ad.document.name 
            for ad in architecture.architecturedocument_set.all()
        ]
        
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

    return JsonResponse(result_list, safe=False)

# http://localhost:8000/api/documents/{doc_name}/
@csrf_exempt
def get_document(request, doc_name):
    document = Document.objects.filter(name=doc_name).first()
    if not document:
        return JsonResponse({"error": "Document not found"}, status=404)
    
    result = {
        'id': document.id,
        'name': document.name,
        'data': document.data.url if document.data else None
    }
    
    return JsonResponse(result, safe=False)

############################## LINKING LOGIC ################################





"""
docker exec -it crd-hantering-backend-1 uv run python /app/src/manage.py shell

from django.contrib.auth.models import User

# Make super user
User.objects.create_superuser('admin', 'admin@example.com', 'password123')


# Access db thourgh docker
docker exec -it crd-hantering-db-1 psql -U admin CRD

"""