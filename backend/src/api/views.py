from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Tag
from .serializers import TagSerializer 
# Create your views here.

@api_view(['GET'])
def get_tag(request):
    return Response(TagSerializer({'name': "XC70", 'deleted': False, 'color': "#7a735f"}))
