"""REST API ViewSets for CRD entities.

Defines CRUD endpoints for Tag, Product, and Requirement models with filtering,
real-time updates via WebSockets, and proper serialization.
"""

from django.db import transaction
from django.http import HttpResponse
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


def populate_database(request):
    """Dev-endpoint used for populating the database with dummy data"""
    print('Starting database population...')

    # Using atomic transaction guarantees all data is created or none at all
    with transaction.atomic():
        
        # 1. CLEANUP (Optional: remove if you want to keep existing data)
        # We delete in reverse order of dependencies to avoid IntegrityErrors
        Requirement.objects.all().delete()
        Product.objects.all().delete()
        Tag.objects.all().delete()

        # ---------------------------------------------------------
        # 2. CREATE TAGS
        # ---------------------------------------------------------
        tag_security = Tag.objects.create(name='Security', color='#e74c3c')
        tag_ux = Tag.objects.create(name='UX/UI', color='#3498db')
        tag_db = Tag.objects.create(name='Database', color='#f1c40f')
        tag_compliance = Tag.objects.create(name='Compliance', color='#9b59b6')
        
        print(f'Created 4 Tags')

        # ---------------------------------------------------------
        # 3. CREATE PRODUCTS
        # ---------------------------------------------------------
        prod_nexus = Product.objects.create(
            title='Nexus E-Commerce Platform',
            description='A B2B scalable e-commerce solution for enterprise clients.',
            attachments='spec_v1.pdf'
        )
        # Many-to-Many fields must be added after creation
        prod_nexus.tags.add(tag_security, tag_ux)

        prod_inventory = Product.objects.create(
            title='Internal Inventory Tool',
            description='Internal dashboard for warehouse management.'
        )
        prod_inventory.tags.add(tag_db)

        print(f'Created 2 Products')

        # ---------------------------------------------------------
        # 4. CREATE ARCHITECTURE REQUIREMENTS (PARENTS)
        # ---------------------------------------------------------
        # PK 1
        req_auth_arch = Requirement.objects.create(
            title='Authentication Architecture',
            description='Core system for handling user identity and access management.',
            importance='ARCHITECTURE',
            parent=None,
            groupId=None
        )
        req_auth_arch.tags.add(tag_security, tag_compliance)
        req_auth_arch.products.add(prod_nexus, prod_inventory)

        # PK 2
        req_reporting_arch = Requirement.objects.create(
            title='Reporting Module',
            description='System for generating financial and stock reports.',
            importance='ARCHITECTURE',
            parent=None,
            groupId=None
        )
        req_reporting_arch.tags.add(tag_db)
        req_reporting_arch.products.add(prod_inventory)

        print(f'Created Architecture Parents')

        # ---------------------------------------------------------
        # 5. CREATE CHILD REQUIREMENTS (GROUPS & MOSCOW)
        # ---------------------------------------------------------

        # --- Group 100: Login Methods (Parent: Auth Arch) ---
        
        # PK 3 (Must)
        req_email = Requirement.objects.create(
            title='User Login via Email',
            description='Users must be able to log in using a standard email/password.',
            importance='MUST',
            parent=req_auth_arch,
            groupId=100
        )
        req_email.tags.add(tag_security)
        req_email.products.add(prod_nexus, prod_inventory)

        # PK 4 (Should)
        req_sso = Requirement.objects.create(
            title='User Login via SSO',
            description='Users should be able to log in using Corporate Single Sign-On (SAML).',
            importance='SHOULD',
            parent=req_auth_arch,
            groupId=100,
            attachments='sso_config.png'
        )
        req_sso.tags.add(tag_security, tag_compliance)
        req_sso.products.add(prod_nexus)

        # PK 5 (Could)
        req_bio = Requirement.objects.create(
            title='Biometric Login',
            description='Users could log in using FaceID or Fingerprint.',
            importance='COULD',
            parent=req_auth_arch,
            groupId=100
        )
        req_bio.tags.add(tag_ux)
        req_bio.products.add(prod_nexus)

        # --- Group 101: Security (Parent: Auth Arch) ---

        # PK 6 (Must)
        req_2fa = Requirement.objects.create(
            title='Two-Factor Authentication',
            description='System must enforce 2FA for all admin accounts.',
            importance='MUST',
            parent=req_auth_arch,
            groupId=101
        )
        req_2fa.tags.add(tag_security)
        req_2fa.products.add(prod_nexus, prod_inventory)

        # --- Group 200: Exports (Parent: Reporting Module) ---

        # PK 7 (Must)
        req_csv = Requirement.objects.create(
            title='Export to CSV',
            description='Admins must be able to export weekly inventory logs to CSV.',
            importance='MUST',
            parent=req_reporting_arch,
            groupId=200
        )
        req_csv.tags.add(tag_db)
        req_csv.products.add(prod_inventory)

        # PK 8 (Could)
        req_pdf = Requirement.objects.create(
            title='Export to PDF with Graphs',
            description='Admins could export visual reports to PDF.',
            importance='COULD',
            parent=req_reporting_arch,
            groupId=200
        )
        req_pdf.tags.add(tag_ux)
        req_pdf.products.add(prod_inventory)

    print('Success: Database populated with fixture data.')
    return HttpResponse('Database populated!')


def clear_database(request):
    """Dev-endpoint for clear the database from all data related to the CRD application"""
    count_req, _ = Requirement.objects.all().delete()
    count_prd, _ = Product.objects.all().delete()
    count_tag, _ = Tag.objects.all().delete()

    response = f'''
        Database cleared:
        <ul>
            <li>{count_req} requirements removed\n</li>
            <li>{count_prd} products removed\n</li>
            <li>{count_tag} tags removed\n</li>
        </ul>
    '''

    return HttpResponse(response)