from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from api.models import Product
from api.serializers import ProductSerializer 


def _broadcast_product_event(event, payload):
    """
    Hjälpfunktion för att skicka WS-event till 'products'-gruppen.
    event: t.ex. 'created', 'updated', 'deleted', 'restored'
    payload: typiskt serializer.data
    """
    channel_layer = get_channel_layer()
    if channel_layer is None:
        # I dev kan detta vara None om Channels inte är konfat, faila tyst
        return

    async_to_sync(channel_layer.group_send)(
        "products",
        {
            "type": "products.message",
            "data": {
                "event": event,
                "model": "product",
                "payload": payload,
            },
        }
    )


''' Views for product '''   

@api_view(['GET'])
def get_products(request):
   ''' Get all non-deleted products'''
   products = Product.objects.filter(deleted=False)
   serializer = ProductSerializer(products, many=True)
   return Response(serializer.data)


@api_view(['GET'])
def get_product_by_id(request, product_id):
    """Get product by id"""
    try:
        product = Product.objects.get(id=product_id)
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['POST'])
def create_product(request):
    """Create a new product"""
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        product = serializer.save()

        print("PRODUCT CREATED IN DB:", product.id, product.name)
        
        # WS-event: product created
        _broadcast_product_event("created", serializer.data)

        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_product(request, product_id):
   ''' Update an existing product '''
   try:
      product = Product.objects.get(id=product_id)
      serializer = ProductSerializer(product, data=request.data)
      if serializer.is_valid():
        serializer.save()

        # WS-event: product updated
        _broadcast_product_event("updated", serializer.data)

        return Response(serializer.data)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   except Product.DoesNotExist:
      return Response(
         {'error:' 'Product not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   

@api_view(['DELETE'])
def delete_product(request, product_id):
   ''' Soft delete a product by setting deleted = True'''
   try:
      product = Product.objects.get(id=product_id)
      product.deleted = True
      product.save()

      # Vi vill skicka med uppdaterad state (deleted=True)
      serializer = ProductSerializer(product)

      # WS-event: product deleted (soft delete)
      _broadcast_product_event("deleted", serializer.data)

      return Response(
         {'message': 'Product deleted successfully'},
         status=status.HTTP_204_NO_CONTENT
      )
   except Product.DoesNotExist:
      return Response(
         {'error:' 'Product not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   

@api_view(['PATCH'])
def undelete_product(request, product_id):
    """Restore a soft-deleted product by setting deleted=False"""
    try:
        product = Product.objects.get(id=product_id)
        if not product.deleted:
            return Response(
                {'message': 'Product is not deleted'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        product.deleted = False
        product.save()

        serializer = ProductSerializer(product)

        # WS-event: product restored
        _broadcast_product_event("restored", serializer.data)

        return Response(serializer.data, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
