from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Tag
from .serializers import TagSerializer 
# Create your views here.

@api_view(['GET'])
def get_all_tags(request):
   ''' Get all non-deleted tags '''
   tags = Tag.objects.filter(deleted=False)
   TagSerializer = TagSerializer(tags, many=True)
   return Response(TagSerializer.data)

@api_view(['GET'])
def get_tag_by_id(request, tag_id):
   ''' Get a tag by specific id '''

   try:
      tag = Tag.objects.get(id=tag_id, deleted=False)
      serializer = TagSerializer(serializer.data)
      return Response(serializer.data)
   except Tag.DoesNotExist:
      return Response(
         {'error:' 'Tag not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   
@api_view(['POST'])
def create_tag(request):
   ''' Create a new tag '''
   serializer = TagSerializer(data=request.data)
   if serializer.is_valid():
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
        return Response(serializer.data)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   except Tag.DoesNotExist:
      return Response(
         {'error:' 'Tag not found'},
         status = status.HTTP_404_NOT_FOUND
        )
   

@api_view(['DELETE'])
def delete_tag(request, tag_id):
   ''' Soft delete a tag by setting deleted = True'''
   try:
      tag = Tag.objects.get(id=tag_id)
      tag.deleted= True
      tag.save()
      return Response(
         {'message': 'Tag deleted successfully'},
         status=status.HTTP_204_NO_CONTENT
      )
   except Tag.DoesNotExist:
      return Response(
         {'error:' 'Tag not found'},
         status = status.HTTP_404_NOT_FOUND
        )