from rest_framework import serializers
from .models import Tag, Product, ProductTag, Architecture, Document

'''
TEMPLATE FOR CRUD SERIALIZER

class YourModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = YourModel
        fields = '__all__'
'''

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'
    
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ProductTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTag
        fields = '__all__'

class ArchitectureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Architecture
        fields = '__all__'

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        field = '__all__'