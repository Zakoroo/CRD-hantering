from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from api.models import Tag
from api.serializers import TagSerializer


def _broadcast_tag_event(event, payload):
    """
    Hjälpfunktion för att skicka WS-event till 'tags'-gruppen.
    event: t.ex. 'created', 'updated', 'deleted', 'restored'
    payload: typiskt serializer.data
    """
    channel_layer = get_channel_layer()
    if channel_layer is None:
        # I dev kan detta vara None om Channels inte är konfat, faila tyst
        return

    async_to_sync(channel_layer.group_send)(
        "tags",
        {
            "type": "tags.message",
            "data": {
                "event": event,
                "model": "tag",
                "payload": payload,
            },
        }
    )


''' Views for tags ''' 

@api_view(['GET'])
def get_tags(request):
   ''' Get all non-deleted tags '''
   tags = Tag.objects.filter(deleted=False)
   serializer = TagSerializer(tags, many=True)
   return Response(serializer.data)


@api_view(['GET'])
def get_tag_by_id(request, tag_id):
   ''' Get a tag by specific id '''
   try:
      tag = Tag.objects.get(id=tag_id, deleted=False)
      serializer = TagSerializer(tag)
      return Response(serializer.data)
   except Tag.DoesNotExist:
      return Response(
         {'error:' 'Tag not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   

@api_view(['POST'])
def create_tag(request):
    """Create a new tag"""
    serializer = TagSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()

        # WS-event: tag created
        _broadcast_tag_event("created", serializer.data)

        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_tag(request, tag_id):
   ''' Update an existing tag '''
   try:
      tag = Tag.objects.get(id=tag_id)
      serializer = TagSerializer(tag, data=request.data)
      if serializer.is_valid():
        serializer.save()

        # WS-event: tag updated
        _broadcast_tag_event("updated", serializer.data)

        return Response(serializer.data)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   except Tag.DoesNotExist:
      return Response(
         {'error:' 'Tag not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   

@api_view(['DELETE'])
def delete_tag(request, tag_id):
    """Soft delete a tag by setting deleted = True"""
    try:
        tag = Tag.objects.get(id=tag_id)
        tag.deleted = True
        tag.save()

        # Skicka med nya staten (deleted=True)
        serializer = TagSerializer(tag)

        # WS-event: tag deleted (soft delete)
        _broadcast_tag_event("deleted", serializer.data)

        return Response(
            {'message': 'Tag deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )
    except Tag.DoesNotExist:
        return Response(
            {'error': 'Tag not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PATCH'])
def undelete_tag(request, tag_id):
    """Restore a soft-deleted tag by setting deleted=False"""
    try:
        tag = Tag.objects.get(id=tag_id)
        if not tag.deleted:
            return Response(
                {'message': 'Tag is not deleted'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        tag.deleted = False
        tag.save()
        serializer = TagSerializer(tag)

        # WS-event: tag restored
        _broadcast_tag_event("restored", serializer.data)

        return Response(serializer.data, status=status.HTTP_200_OK)
    except Tag.DoesNotExist:
        return Response(
            {'error': 'Tag not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
