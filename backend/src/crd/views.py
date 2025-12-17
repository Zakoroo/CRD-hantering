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


class RequirementViewSet(RealtimeViewMixin, viewsets.ModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer


# def get_products(request):
#     all_products = [
#         {
#             'id': product.pk,
#             'name': product.name,
#             'count': Requirement.objects.filter(),
#         } for product in Product.objects.all()
#     ]
    
#     return JsonResponse(list(all_products))


# def get_tags(request):
#     all_tags = Tag.objects.all().values(
#         'id',
#         'color',
#         label = 'name'
#     )

#     return JsonResponse(list(all_tags))


# def get_requirements(request):
#     """
#     id: 103,
#     groupId: 1003, // Product id ref
#     importance: "ARCHITECTURE", // 
#     title: "Payments processing architecture",
#     description:
#       "Dedicated payments domain with idempotent APIs and compensating actions.",
#     tags: "Payments, Backend, Compliance, API",
#     attachments: null,
#     productIds: [1, 2, 3, 19, 13],
#     """

    
