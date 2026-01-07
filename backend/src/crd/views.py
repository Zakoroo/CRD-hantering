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


from django.db import transaction
from django.http import HttpResponse
# Import your models here, e.g.:
# from .models import Requirement, Product, Tag

def populate_database(request):
    """
    Populates the database using the data structure from newdummy.js.
    """
    print('Starting database population...')

    # --- DATA DEFINITIONS (Converted from JS to Python) ---
    
    tags_data = [
        {"id": 1, "label": "Payments", "color": "#2ecc71"},
        {"id": 2, "label": "Security", "color": "#e74c3c"},
        {"id": 3, "label": "Performance", "color": "#f1c40f"},
        {"id": 4, "label": "Compliance", "color": "#9b59b6"},
        {"id": 5, "label": "UX", "color": "#3498db"},
        {"id": 6, "label": "Accessibility", "color": "#1abc9c"},
        {"id": 7, "label": "Mobile", "color": "#e67e22"},
        {"id": 8, "label": "Web", "color": "#34495e"},
        {"id": 9, "label": "Backend", "color": "#7f8c8d"},
        {"id": 10, "label": "Reporting", "color": "#27ae60"},
        {"id": 11, "label": "Logging", "color": "#d35400"},
        {"id": 12, "label": "Analytics", "color": "#2980b9"},
        {"id": 13, "label": "Notifications", "color": "#8e44ad"},
        {"id": 14, "label": "Onboarding", "color": "#16a085"},
        {"id": 15, "label": "Admin", "color": "#c0392b"},
        {"id": 16, "label": "KYC", "color": "#f39c12"},
        {"id": 17, "label": "API", "color": "#2c3e50"},
        {"id": 18, "label": "Fraud", "color": "#e84393"},
        {"id": 19, "label": "Infrastructure", "color": "#636e72"},
        {"id": 20, "label": "Observability", "color": "#0984e3"},
        {"id": 21, "label": "RBAC", "color": "#fdcb6e"},
        {"id": 22, "label": "Data", "color": "#00b894"},
        {"id": 23, "label": "Search", "color": "#00cec9"},
        {"id": 24, "label": "Documents", "color": "#fab1a0"},
        {"id": 25, "label": "Risk", "color": "#ff7675"},
        {"id": 26, "label": "Core", "color": "#a29bfe"},
    ]

    products_data = [
        {"id": 1, "name": "Mobile Banking App (iOS)"},
        {"id": 2, "name": "Mobile Banking App (Android)"},
        {"id": 3, "name": "Web Banking Portal"},
        {"id": 4, "name": "Internal Admin Portal"},
        {"id": 5, "name": "Loan Application Flow"},
        {"id": 6, "name": "Mortgage Calculator"},
        {"id": 7, "name": "Card Management Service"},
        {"id": 8, "name": "KYC Verification Service"},
        {"id": 9, "name": "Fraud Detection Engine"},
        {"id": 10, "name": "Notification Service"},
        {"id": 11, "name": "Reporting Dashboard"},
        {"id": 12, "name": "Customer Support Chat"},
        {"id": 13, "name": "API Gateway"},
        {"id": 14, "name": "Authentication Service"},
        {"id": 15, "name": "Logging & Monitoring"},
        {"id": 16, "name": "Analytics Platform"},
        {"id": 17, "name": "Document Upload Service"},
        {"id": 18, "name": "Onboarding Wizard"},
        {"id": 19, "name": "Payments Processor"},
        {"id": 20, "name": "Savings Goals Module"},
        {"id": 21, "name": "Standing Order Manager"},
        {"id": 22, "name": "FX Conversion Service"},
        {"id": 23, "name": "Investment Overview"},
        {"id": 24, "name": "Open Banking API"},
        {"id": 25, "name": "Credit Scoring Engine"},
        {"id": 26, "name": "Core Banking Adapter"},
        {"id": 27, "name": "Customer Data Platform"},
        {"id": 28, "name": "Search Service"},
        {"id": 29, "name": "Data Warehouse ETL"},
        {"id": 30, "name": "Service Mesh"},
        {"id": 31, "name": "Feature Flag Service"},
        {"id": 32, "name": "Audit Trail Service"},
        {"id": 33, "name": "Consent Manager"},
        {"id": 34, "name": "Risk Rules Engine"},
        {"id": 35, "name": "Rate Limiting Service"},
    ]

    # Full requirements list (Architectures + Groups)
    requirements_data = [
        # --- ARCHITECTURE ---
        {"id": 101, "groupId": 1001, "importance": "ARCHITECTURE", "title": "Authentication architecture", "description": "Centralised authentication using BankID and OAuth2/OIDC for all channels.", "tagIds": [2, 9, 17], "attachments": "auth-context-diagram.png", "productIds": [1, 2, 3, 14, 13]},
        {"id": 102, "groupId": 1002, "importance": "ARCHITECTURE", "title": "Account overview aggregation", "description": "Single aggregation service for balances and recent transactions.", "tagIds": [9, 3, 17], "attachments": None, "productIds": [1, 2, 3, 26]},
        {"id": 103, "groupId": 1003, "importance": "ARCHITECTURE", "title": "Payments processing architecture", "description": "Dedicated payments domain with idempotent APIs and compensating actions.", "tagIds": [1, 9, 4, 17], "attachments": None, "productIds": [1, 2, 3, 19, 13]},
        {"id": 104, "groupId": 1004, "importance": "ARCHITECTURE", "title": "Notifications architecture", "description": "Central event bus fan-out to push, email and in-app notifications.", "tagIds": [13, 9, 3], "attachments": None, "productIds": [1, 2, 3, 10, 16]},
        {"id": 105, "groupId": 1005, "importance": "ARCHITECTURE", "title": "Transactions querying architecture", "description": "Read-optimised store for recent transactions with filtering and search.", "tagIds": [9, 3, 12, 23], "attachments": None, "productIds": [1, 2, 3, 28, 16]},
        {"id": 106, "groupId": 1006, "importance": "ARCHITECTURE", "title": "Admin portal architecture", "description": "Isolated admin frontend talking to internal admin APIs with strict RBAC.", "tagIds": [15, 2, 9, 21], "attachments": None, "productIds": [4]},
        {"id": 107, "groupId": 1007, "importance": "ARCHITECTURE", "title": "Onboarding & KYC architecture", "description": "Separated onboarding flow service integrated with external KYC provider.", "tagIds": [14, 16, 4, 9], "attachments": None, "productIds": [1, 2, 3, 8, 18]},
        {"id": 108, "groupId": 1008, "importance": "ARCHITECTURE", "title": "Reporting & data warehouse", "description": "ETL pipeline from core systems into a central data warehouse for reporting.", "tagIds": [10, 12, 9, 22], "attachments": None, "productIds": [11, 29]},
        {"id": 109, "groupId": 1009, "importance": "ARCHITECTURE", "title": "Logging & monitoring platform", "description": "Central logging, metrics and alerting platform integrated with all services.", "tagIds": [11, 20, 9, 19], "attachments": None, "productIds": [15, 30]},
        {"id": 110, "groupId": 1010, "importance": "ARCHITECTURE", "title": "Scalable API platform", "description": "API gateway with rate limiting, caching and autoscaling of backend services.", "tagIds": [3, 9, 17, 19], "attachments": None, "productIds": [13, 35]},
        {"id": 111, "groupId": 1011, "importance": "ARCHITECTURE", "title": "Accessibility baseline architecture", "description": "Shared UI components designed to meet accessibility requirements.", "tagIds": [6, 5, 8], "attachments": None, "productIds": [3, 4]},
        {"id": 112, "groupId": 1012, "importance": "ARCHITECTURE", "title": "Fraud detection & signals", "description": "Event-driven fraud signals pipeline with scoring and step-up verification.", "tagIds": [18, 2, 12, 9], "attachments": None, "productIds": [9, 19, 13, 34]},
        {"id": 113, "groupId": 1013, "importance": "ARCHITECTURE", "title": "Documents & uploads", "description": "Secure document upload and storage with virus scanning and audit trail.", "tagIds": [24, 2, 4, 9], "attachments": None, "productIds": [17, 32]},
        {"id": 114, "groupId": 1014, "importance": "ARCHITECTURE", "title": "Consent & Open Banking", "description": "Central consent manager for PSD2/Open Banking scopes and revocation.", "tagIds": [4, 2, 17, 22], "attachments": None, "productIds": [24, 33]},
        {"id": 115, "groupId": 1015, "importance": "ARCHITECTURE", "title": "Feature flags & rollout", "description": "Controlled rollouts with feature flags, staged ramp and kill-switches.", "tagIds": [19, 9, 3], "attachments": None, "productIds": [31, 1, 2, 3]},
        {"id": 116, "groupId": 1016, "importance": "ARCHITECTURE", "title": "Customer data platform baseline", "description": "Unified customer profile with event ingestion and privacy controls.", "tagIds": [22, 12, 4, 9], "attachments": None, "productIds": [27, 16, 29]},
        {"id": 117, "groupId": 1017, "importance": "ARCHITECTURE", "title": "Audit trail & immutability", "description": "Append-only audit trail for sensitive operations with retention policies.", "tagIds": [4, 2, 11, 9], "attachments": None, "productIds": [32, 15]},
        {"id": 118, "groupId": 1018, "importance": "ARCHITECTURE", "title": "Risk rules engine integration", "description": "Configurable risk rules engine integrated into onboarding and payments.", "tagIds": [25, 4, 9, 12], "attachments": None, "productIds": [34, 25, 19, 8]},
        {"id": 119, "groupId": 1019, "importance": "ARCHITECTURE", "title": "Search architecture", "description": "Central search service with indexing, relevance tuning and access control.", "tagIds": [23, 9, 3, 2], "attachments": None, "productIds": [28, 4, 3]},
        {"id": 120, "groupId": 1020, "importance": "ARCHITECTURE", "title": "Core banking integration layer", "description": "Adapters and contracts for core banking, with retries and circuit breakers.", "tagIds": [26, 9, 3, 19], "attachments": None, "productIds": [26, 13]},

        # --- REQUIREMENTS (Groups) ---
        {"id": 1, "groupId": 1, "importance": "MUST", "title": "User can log in with BankID in mobile apps", "description": "Allow customers to log in using BankID in both iOS and Android apps.", "tagIds": [2, 7, 5], "attachments": "login-flow-mobile.png, auth-sequence-mobile.pdf", "architectureIds": [101], "productIds": [1, 2, 3, 14, 13]},
        {"id": 2, "groupId": 1, "importance": "SHOULD", "title": "Remember trusted device", "description": "Remember trusted devices for 30 days to reduce login friction.", "tagIds": [2, 5, 7], "attachments": None, "architectureIds": [101], "productIds": [1, 2, 3, 14, 13]},
        {"id": 3, "groupId": 1, "importance": "COULD", "title": "Biometric fallback when BankID is unavailable", "description": "Offer FaceID/TouchID/Android biometrics when BankID is temporarily unavailable.", "tagIds": [2, 5, 7], "attachments": None, "architectureIds": [101], "productIds": [1, 2, 3, 14, 13]},
        {"id": 4, "groupId": 2, "importance": "MUST", "title": "Account overview loads under 2 seconds", "description": "Display all accounts and balances within 2 seconds for 95% of requests.", "tagIds": [3, 5, 8, 7], "attachments": "account-overview-wireframe.png", "architectureIds": [102], "productIds": [1, 2, 3, 26]},
        {"id": 5, "groupId": 2, "importance": "SHOULD", "title": "Display last 10 transactions per account", "description": "Show the 10 most recent transactions directly in the overview screen.", "tagIds": [5, 8, 7], "attachments": None, "architectureIds": [102, 105], "productIds": [1, 2, 3, 26]},
        {"id": 6, "groupId": 3, "importance": "MUST", "title": "Single domestic payment", "description": "Support single domestic payments with OCR and message to recipient.", "tagIds": [1, 4, 5], "attachments": None, "architectureIds": [103], "productIds": [1, 2, 3, 19, 13]},
        {"id": 7, "groupId": 4, "importance": "MUST", "title": "Scheduled domestic payments", "description": "Allow users to schedule future-dated domestic payments.", "tagIds": [1, 5, 8, 7], "attachments": None, "architectureIds": [103], "productIds": [1, 2, 3, 19, 13]},
        {"id": 8, "groupId": 4, "importance": "COULD", "title": "Payment templates for frequent payees", "description": "Let users save and reuse templates for frequently used recipients.", "tagIds": [1, 5, 7], "attachments": None, "architectureIds": [103], "productIds": [1, 2, 3, 19, 13]},
        {"id": 9, "groupId": 5, "importance": "MUST", "title": "Push notification on incoming salary", "description": "Send push notification when salary is detected on a salary-marked account.", "tagIds": [13, 12, 7], "attachments": None, "architectureIds": [104], "productIds": [1, 2, 3, 10, 16]},
        {"id": 10, "groupId": 5, "importance": "SHOULD", "title": "Email notification for large outgoing payments", "description": "Notify customers by email when outgoing payments exceed configured threshold.", "tagIds": [13, 2, 8], "attachments": None, "architectureIds": [104], "productIds": [1, 2, 3, 10, 16]},
        {"id": 11, "groupId": 5, "importance": "COULD", "title": "In-app notification center", "description": "Aggregate all notifications in an in-app notification center.", "tagIds": [13, 5, 7, 8], "attachments": None, "architectureIds": [104], "productIds": [1, 2, 3, 10, 16]},
        {"id": 12, "groupId": 6, "importance": "MUST", "title": "Admin can search customers by SSN", "description": "Allow internal staff to search and open customer overview by SSN.", "tagIds": [15, 9, 2, 21], "attachments": None, "architectureIds": [106, 119], "productIds": [4]},
        {"id": 13, "groupId": 7, "importance": "MUST", "title": "Admin can view customer profile with access control", "description": "Admins can access customer profile screens only with proper roles.", "tagIds": [15, 2, 21], "attachments": None, "architectureIds": [106], "productIds": [4]},
        {"id": 14, "groupId": 7, "importance": "SHOULD", "title": "Admin can impersonate customer in read-only mode", "description": "Admins can open customer’s view in read-only mode for troubleshooting.", "tagIds": [15, 4, 5, 21], "attachments": None, "architectureIds": [106], "productIds": [4]},
        {"id": 15, "groupId": 8, "importance": "MUST", "title": "Digital onboarding with KYC", "description": "New customers can onboard digitally using KYC service and BankID.", "tagIds": [14, 16, 4, 7, 8], "attachments": "kyc-flow.png", "architectureIds": [107, 101], "productIds": [1, 2, 3, 8, 18]},
        {"id": 16, "groupId": 8, "importance": "SHOULD", "title": "Pre-filled forms based on BankID data", "description": "Use BankID and KYC data to prefill onboarding forms where allowed.", "tagIds": [14, 5, 4], "attachments": None, "architectureIds": [107, 101], "productIds": [1, 2, 3, 8, 18]},
        {"id": 17, "groupId": 8, "importance": "COULD", "title": "Real-time risk scoring during onboarding", "description": "Perform real-time risk scoring to adapt onboarding questions.", "tagIds": [14, 12, 25, 4], "attachments": None, "architectureIds": [107, 118], "productIds": [1, 2, 3, 8, 18]},
        {"id": 18, "groupId": 9, "importance": "MUST", "title": "Fraud scoring for high-risk payments", "description": "Apply fraud scoring to payments above threshold and require step-up verification.", "tagIds": [18, 2, 1, 25], "attachments": None, "architectureIds": [112, 103, 118], "productIds": [9, 19, 13, 34]},
        {"id": 19, "groupId": 10, "importance": "MUST", "title": "Customers can upload documents in onboarding", "description": "Document upload with status tracking and secure storage.", "tagIds": [24, 14, 2], "attachments": None, "architectureIds": [113, 107], "productIds": [17, 32]},
        {"id": 20, "groupId": 10, "importance": "COULD", "title": "Automatic document classification", "description": "Auto-classify uploaded documents and suggest missing documents.", "tagIds": [24, 12, 5], "attachments": None, "architectureIds": [113, 116], "productIds": [17, 32]},
        {"id": 21, "groupId": 11, "importance": "MUST", "title": "Structured application logs", "description": "All services must log in structured JSON format with correlation IDs.", "tagIds": [11, 20, 9], "attachments": None, "architectureIds": [109, 117], "productIds": [15, 30]},
        {"id": 22, "groupId": 11, "importance": "SHOULD", "title": "Central log aggregation", "description": "All logs should be aggregated in a central logging platform.", "tagIds": [11, 20, 3], "attachments": None, "architectureIds": [109], "productIds": [15, 30]},
        {"id": 23, "groupId": 12, "importance": "MUST", "title": "API gateway p95 latency under 300 ms", "description": "For core banking APIs, p95 latency must be below 300 ms under normal load.", "tagIds": [3, 9, 17, 19], "attachments": None, "architectureIds": [110, 120], "productIds": [13, 35]},
        {"id": 24, "groupId": 13, "importance": "MUST", "title": "Rate limiting for public APIs", "description": "Protect public APIs with per-client rate limiting and burst control.", "tagIds": [2, 17, 19, 3], "attachments": None, "architectureIds": [110], "productIds": [13, 35]},
        {"id": 25, "groupId": 13, "importance": "SHOULD", "title": "Per-endpoint quotas with dashboards", "description": "Expose quota consumption per endpoint to internal dashboards.", "tagIds": [17, 12, 15], "attachments": None, "architectureIds": [110, 108], "productIds": [13, 35]},
        {"id": 26, "groupId": 14, "importance": "MUST", "title": "WCAG AA compliance for public web", "description": "Public web pages must meet WCAG 2.1 AA for key customer flows.", "tagIds": [6, 5, 8], "attachments": None, "architectureIds": [111], "productIds": [3, 4]},
        {"id": 27, "groupId": 15, "importance": "MUST", "title": "Customer can revoke consents", "description": "Customers can view and revoke PSD2/Open Banking consents.", "tagIds": [4, 2, 5, 17], "attachments": None, "architectureIds": [114], "productIds": [24, 33]},
        {"id": 28, "groupId": 15, "importance": "COULD", "title": "Consent change notifications", "description": "Notify customer when consent scopes change or are revoked.", "tagIds": [13, 4, 2], "attachments": None, "architectureIds": [114, 104], "productIds": [24, 33]},
        {"id": 29, "groupId": 16, "importance": "MUST", "title": "Kill-switch for risky releases", "description": "All critical flows must support instant kill-switch rollback via feature flags.", "tagIds": [19, 9, 3], "attachments": None, "architectureIds": [115], "productIds": [31, 1, 2, 3]},
        {"id": 30, "groupId": 17, "importance": "MUST", "title": "Customer search in admin returns within 1s", "description": "Admin customer search should return results in under 1 second for common queries.", "tagIds": [23, 15, 3], "attachments": None, "architectureIds": [119], "productIds": [28, 4, 3]},
        {"id": 31, "groupId": 17, "importance": "SHOULD", "title": "Search supports partial matches and synonyms", "description": "Support partial queries, synonyms and typo tolerance.", "tagIds": [23, 5, 12], "attachments": None, "architectureIds": [119], "productIds": [28, 4, 3]},
        {"id": 32, "groupId": 17, "importance": "COULD", "title": "Search relevance tuning UI", "description": "Provide internal UI to tune relevance and boosting rules.", "tagIds": [23, 15, 5], "attachments": None, "architectureIds": [119, 106], "productIds": [28, 4, 3]},
        {"id": 33, "groupId": 18, "importance": "MUST", "title": "Daily regulatory export", "description": "Generate daily export files for regulatory reporting in CSV format.", "tagIds": [10, 4, 9, 22], "attachments": None, "architectureIds": [108, 117], "productIds": [11, 29]},
        {"id": 34, "groupId": 18, "importance": "SHOULD", "title": "Self-service reporting dashboard", "description": "Provide a configurable dashboard for internal reporting users.", "tagIds": [10, 5, 8, 12], "attachments": None, "architectureIds": [108], "productIds": [11, 29]},
        {"id": 35, "groupId": 19, "importance": "MUST", "title": "Audit trail for admin actions", "description": "All admin actions must be recorded in an append-only audit trail.", "tagIds": [4, 2, 11, 15], "attachments": None, "architectureIds": [117, 106], "productIds": [32, 15]},
        {"id": 36, "groupId": 20, "importance": "MUST", "title": "FX conversion quote and confirmation", "description": "Show FX quote, fees and final amount before confirming conversion.", "tagIds": [1, 4, 5], "attachments": None, "architectureIds": [103], "productIds": [22, 3, 1, 2, 19, 13]},
        {"id": 37, "groupId": 20, "importance": "COULD", "title": "FX rate alerts", "description": "Users can set FX rate alerts for target thresholds.", "tagIds": [13, 5, 12], "attachments": None, "architectureIds": [104], "productIds": [22, 10, 16]},
        {"id": 38, "groupId": 21, "importance": "MUST", "title": "Create savings goal with monthly target", "description": "Users can create a savings goal with a monthly contribution target.", "tagIds": [5, 7, 8], "attachments": None, "architectureIds": [115], "productIds": [20, 1, 2, 3]},
        {"id": 39, "groupId": 22, "importance": "MUST", "title": "Create standing order", "description": "Users can create standing orders with start date and recurrence.", "tagIds": [1, 5, 4], "attachments": None, "architectureIds": [103], "productIds": [21, 19, 1, 2, 3, 13]},
        {"id": 40, "groupId": 22, "importance": "SHOULD", "title": "Pause and resume standing order", "description": "Users can pause and resume standing orders without deleting them.", "tagIds": [1, 5], "attachments": None, "architectureIds": [103], "productIds": [21, 19, 1, 2, 3, 13]},
        {"id": 41, "groupId": 23, "importance": "MUST", "title": "Circuit breaker on core banking calls", "description": "Use circuit breakers and retries with jitter for core banking dependencies.", "tagIds": [26, 19, 3, 9], "attachments": None, "architectureIds": [120], "productIds": [26, 13]},
        {"id": 42, "groupId": 24, "importance": "MUST", "title": "Unified customer profile available to analytics", "description": "Expose unified customer profile events for analytics and reporting.", "tagIds": [22, 12, 4], "attachments": None, "architectureIds": [116], "productIds": [27, 16, 29]},
        {"id": 43, "groupId": 24, "importance": "COULD", "title": "Customer segmentation rules", "description": "Support segmentation rules for targeted insights and campaigns.", "tagIds": [12, 22], "attachments": None, "architectureIds": [116], "productIds": [27, 16, 29]},
    ]
    
    # Using atomic transaction guarantees all data is created or none at all
    with transaction.atomic():
        
        # 1. CLEANUP (Delete in reverse dependency order)
        print('Cleaning old data...')
        Requirement.objects.all().delete()
        Product.objects.all().delete()
        Tag.objects.all().delete()

        # ---------------------------------------------------------
        # 2. CREATE TAGS
        # ---------------------------------------------------------
        tag_map = {}
        for t in tags_data:
            obj = Tag.objects.create(
                name=t['label'],
                color=t.get('color', '#95a5a6')  # Default gray if missing
            )
            tag_map[t['id']] = obj
        
        print(f'Created {len(tag_map)} Tags')

        # ---------------------------------------------------------
        # 3. CREATE PRODUCTS
        # ---------------------------------------------------------
        prod_map = {}
        for p in products_data:
            # Note: JS uses 'name', Django model uses 'title'
            obj = Product.objects.create(
                title=p['name'],
                description="Imported product data.",
            )
            prod_map[p['id']] = obj
            
        print(f'Created {len(prod_map)} Products')

        # ---------------------------------------------------------
        # 4. CREATE REQUIREMENTS (PASS 1: OBJECTS)
        # ---------------------------------------------------------
        req_map = {}
        
        for r in requirements_data:
            # Create the Requirement object without M2M or Parent first
            obj = Requirement.objects.create(
                title=r['title'],
                description=r['description'],
                importance=r['importance'],
                groupId=r.get('groupId'), # Use .get() as architectures might not have groupId
                attachments=r.get('attachments')
                # Parent is skipped in Pass 1 to avoid "Parent not found" errors
            )
            req_map[r['id']] = obj

            # Add M2M Tags
            if 'tagIds' in r:
                tags_to_add = [tag_map[tid] for tid in r['tagIds'] if tid in tag_map]
                obj.tags.add(*tags_to_add)

            # Add M2M Products
            if 'productIds' in r:
                prods_to_add = [prod_map[pid] for pid in r['productIds'] if pid in prod_map]
                obj.products.add(*prods_to_add)
                
        # ---------------------------------------------------------
        # 5. LINK PARENTS / ARCHITECTURE (PASS 2)
        # ---------------------------------------------------------
        count_linked = 0
        for r in requirements_data:
            if 'architectureIds' in r and r['architectureIds']:
                # The data allows multiple architectures, but the current model likely
                # uses a single "parent" ForeignKey. We pick the first one.
                parent_id = r['architectureIds'][0]
                
                if parent_id in req_map:
                    obj = req_map[r['id']]
                    obj.parent = req_map[parent_id]
                    obj.save()
                    count_linked += 1

        print(f'Created {len(req_map)} Requirements ({count_linked} linked to parents)')

    print('Success: Database populated with new dummy data.')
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