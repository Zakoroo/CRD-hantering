from rest_framework import serializers
from .models import *


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title']


class RequirementSerializer(serializers.ModelSerializer):
    productIds =  serializers.PrimaryKeyRelatedField(
        many = True,
        queryset = Product.objects.all(),
        source = 'products',
        required = False
    )

    architectureIds = serializers.PrimaryKeyRelatedField(
        many = True,
        queryset = Architecture.objects.all(),
        source =  'related_architectures',
        required = False
    )

    



