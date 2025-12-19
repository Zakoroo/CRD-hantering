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
            
            # Construct response
            return JsonResponse({
                'success': True,
                'product_id': product.id,
                'name': product.name
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)


# http://localhost:8000/api/tags/ 
def get_tags(request):
    if request.method == 'GET':
        all_tags = Tag.objects.all().values(
            'id',
            'color',
        ).annotate(
            label=F('name')
        )
        
        return JsonResponse(list(all_tags), safe=False)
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
            
            return JsonResponse({'success': True, 'tag_id': tag.id}, status=201)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:    
        return JsonResponse({'error': 'Method not allowed'}, status=405)

# http://localhost:8000/api/requirements/
def get_requirements(request):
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
    elif request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            priority_id = data.get('priority')
            title = data.get('title', 'untitled')
            description = data.get('description')
            architecture_id = data.get('architecture')
            product_ids = data.get('products')
            tag_ids = data.get('tags')
            document_ids = data.get('documents')

            # Validate required fields
            if not priority_id:
                return JsonResponse({'error': 'Priority is required'}, status=400)
            
            try:
                priority = Priority.objects.get(id=priority_id)
            except Priority.DoesNotExist:
                return JsonResponse({'error': 'Priority not found'}, status=404)
            
            # Handle optional architecture
            architecture = None
            if architecture_id:
                try:
                    architecture = Architecture.objects.get(id=architecture_id)
                except Architecture.DoesNotExist:
                    return JsonResponse({'error': 'Architecture not found'}, status=404)
            
            # Create the requirement
            requirement = RequirementPriority.objects.create(
                priority=priority,
                title=title,
                description=description if description else None,
                architecture=architecture
            )
            
            # Handle products if provided
            if product_ids:
                product_id_list = [pid.strip() for pid in product_ids.split(',')]
                for product_id in product_id_list:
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
                tag_id_list = [tid.strip() for tid in tag_ids.split(',')]
                for tag_id in tag_id_list:
                    try:
                        tag = Tag.objects.get(id=tag_id)
                        RequirementPriorityTag.objects.create(
                            tag=tag,
                            requirementPriority=requirement
                        )
                    except Tag.DoesNotExist:
                        pass
            
            # Handle documents if provided
            if document_ids:
                doc_id_list = [did.strip() for did in document_ids.split(',')]
                for doc_id in doc_id_list:
                    try:
                        document = Document.objects.get(id=doc_id)
                        RequirementPriorityDocument.objects.create(
                            requirementPriority=requirement,
                            document=document
                        )
                    except Document.DoesNotExist:
                        pass
            
            return JsonResponse({
                'success': True,
                'requirement_id': requirement.id,
                'title': requirement.title
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

# http://localhost:8000/api/requirement/{prod_id}/
def get_requirement(request, prod_id):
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

# http://localhost:8000/api/architectures/
def get_architectures(request):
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

# http://localhost:8000/api/architecture/{arch_id}/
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

# http://localhost:8000/api/documents/{doc_id}/
def get_document(request, doc_id):
    document = Document.objects.filter(id=doc_id).first()
    if not document:
        return JsonResponse({"error": "Document not found"}, status=404)
    
    result = {
        'id': document.id,
        'name': document.name,
        'data': document.data.url if document.data else None
    }
    
    return JsonResponse(result, safe=False)

@csrf_exempt
def post_tag(request):
    """ Expects 'name', 'color',  'product :<int> can be null', 'requirement: int can be null' """
    if request.method == 'POST':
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
            
            return JsonResponse({'success': True, 'tag_id': tag.id}, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def post_product(request):
    """
    Creates a Product with optional tags
    Expects: 'name' (required), 'description' (optional), 'tags' (optional, list of tag ids)
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            name = data.get('name')
            description = data.get('description')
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
                #tag_id_list = [tid.strip() for tid in tag_ids.split(',')]
                for tag_id in tag_ids:
                    try:
                        tag = Tag.objects.get(id=tag_id)
                        ProductTag.objects.create(product=product, tag=tag)
                    except Tag.DoesNotExist:
                        pass  # Skip invalid tag IDs
            
            return JsonResponse({
                'success': True,
                'product_id': product.id,
                'name': product.name
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def post_requirement(request):
    """
    Expects: 
    - 'priority' (required, Priority ID)
    - 'title' (optional, defaults to 'untitled')
    - 'description' (optional)
    - 'architecture' (optional, Architecture ID or Null)
    - 'products' (optional, list of Product IDs)
    - 'tags' (optional, list of Tag IDs)

    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            importance = data.get('importance')
            title = data.get('title', 'untitled')
            description = data.get('description')
            architecture_id = data.get('architecture')
            product_ids = data.get('products')
            tag_ids = data.get('tags')

            importance_validation = ['must', 'should', 'could']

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
                'requirement_id': requirement.id,
                'title': requirement.title
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

def post_architecture(request):
    """
    Expects:
    
    - 'name',  
    - 'description', 
    - 'tags' (list of tag ids), 
    - 'documents' (list of document ids)
    - 'requirement': id
    """
    try:
        data = json.loads(request.body.decode('utf-8'))
        name = data.get('name')
        description = data.get('description')
        tag_ids = data.get('tags')
        document_ids = data.get('documents')
        requirement_id = data.get('requirement')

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
        if requirement_id:
            try:
                requirement = RequirementPriority.objects.get(id=requirement_id)
                requirement.architecture = architecture
                requirement.save()
            except RequirementPriority.DoesNotExist:
                return JsonResponse({'error': 'Requirement not found'}, status=404)
            
        return JsonResponse({'success': True, 'architecture_id': architecture.id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

"""
docker exec -it crd-hantering-backend-1 uv run python /app/src/manage.py shell

from django.contrib.auth.models import User

# Make super user
User.objects.create_superuser('admin', 'admin@example.com', 'password123')


# Access db thourgh docker
docker exec -it crd-hantering-db-1 psql -U admin CRD

"""