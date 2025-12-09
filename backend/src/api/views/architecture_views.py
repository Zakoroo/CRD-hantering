from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from api.models import Architecture
from api.serializers import ArchitectureSerializer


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
        "architectures",
        {
            "type": "architectures.message",
            "data": {
                "event": event,
                "model": "architectures",
                "payload": payload,
            },
        }
    )




''' Views for architecture '''   

@api_view(['GET'])
def get_architectures(request):
   ''' Get all non-deleted productstags'''
   architectures = Architecture.objects.filter(deleted=False)
   serializer = ArchitectureSerializer(architectures, many=True)
   return Response(serializer.data)


@api_view(['GET'])
def get_architecture_by_id(request, architecture_id):
    """Get producttag by id"""
    try:
        architecture = Architecture.objects.get(id= architecture_id)
        serializer = ArchitectureSerializer(architecture)
        return Response(serializer.data)
    except Architecture.DoesNotExist:
        return Response(
            {'error': 'Architecture not found'},
            status=status.HTTP_404_NOT_FOUND
        )

@api_view(['POST'])
def create_architecture(request):
    """Create a new architecture"""
    serializer = ArchitectureSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        
        # WS-event: architecture created
        _broadcast_product_event("created", serializer.data)
    
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_architecture(request, architecture_id):
   ''' Update an existing architecture '''
   try:
      architecture = Architecture.objects.get(id=architecture)
      serializer = ArchitectureSerializer(architecture, data=request.data)
      if serializer.is_valid():
        serializer.save()

        # WS-event: architecture updated
        _broadcast_product_event("updated", serializer.data)

        return Response(serializer.data)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   except Architecture.DoesNotExist:
      return Response(
         {'error:' 'Architecture not found'},
         status = status.HTTP_404_NOT_FOUND
        )



@api_view(['DELETE'])
def delete_architecture(request, architecture_id):
   ''' Soft delete a architecture by setting deleted = True'''
   try:
      architecture = Architecture.objects.get(id=architecture_id)
      architecture.deleted = True
      architecture.save()

      # Vi vill skicka med uppdaterad state (deleted=True)
      serializer = ArchitectureSerializer(architecture)

      # WS-event: product deleted (soft delete)
      _broadcast_product_event("deleted", serializer.data)

      return Response(
         {'message': 'Architecture deleted successfully'},
         status=status.HTTP_204_NO_CONTENT
      )
   except Architecture.DoesNotExist:
      return Response(
         {'error:' 'Architecture not found'},
         status = status.HTTP_404_NOT_FOUND
        )



@api_view(['PATCH'])
def undelete_architecture(request, architecture_id):
    """Restore a soft-deleted architecture by setting deleted=False"""
    try:
        architecture = Architecture.objects.get(id=architecture_id)
        if not architecture.deleted:
            return Response(
                {'message': 'Architecture is not deleted'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        architecture.deleted = False
        architecture.save()

        serializer = ArchitectureSerializer(architecture)

        # WS-event: product restored
        _broadcast_product_event("restored", serializer.data)

        return Response(serializer.data, status=status.HTTP_200_OK)
    except Architecture.DoesNotExist:
        return Response(
            {'error': 'Architecture not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )

