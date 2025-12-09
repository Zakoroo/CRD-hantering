from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from api.models import ProductTag, Tag, Product
from api.serializers import ProductTagSerializer 

"""
Views for Product tags

GET/ 

"""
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
        "producttags",
        {
            "type": "productstags.message",
            "data": {
                "event": event,
                "model": "producttags",
                "payload": payload,
            },
        }
    )



''' Views for producttag '''   

@api_view(['GET'])
def get_producttags(request):
   ''' Get all non-deleted productstags'''
   producttags = ProductTag.objects.all()
   serializer = ProductTagSerializer(producttags, many=True)
   return Response(serializer.data)



@api_view(['GET'])
def get_producttag_by_id(request, product_id, tag_id):
    """Get producttag by id"""
    try:
        producttag = ProductTag.objects.get(product_id= product_id, tag_id= tag_id)
        serializer = ProductTagSerializer(producttag)
        return Response(serializer.data)
    except ProductTag.DoesNotExist:
        return Response(
            {'error': 'ProductTag not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['POST'])
def create_producttag(request):
    """Create a new producttag"""
    serializer = ProductTagSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        
        # WS-event: producttag created
        _broadcast_product_event("created", serializer.data)
    
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_producttag(request, product_id, tag_id):
   ''' Update an existing producttag '''
   try:
      producttag = ProductTag.objects.get(product_id= product_id, tag_id= tag_id)
      serializer = ProductTagSerializer(producttag)
      if serializer.is_valid():
        serializer.save()

        # WS-event: product updated
        _broadcast_product_event("updated", serializer.data)
        return Response(serializer.data)
      
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   except Product.DoesNotExist:
      return Response(
         {'error:' 'ProductTag not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   