from rest_framework import serializers

# Import all models
from .models import (
    Document,
    Product,
    Architecture,
    ArchitectureTag,
    ArchitectureDocument,
    Tag,
    Priority,
    Requirement,
    RequirementPriority,
    RequirementPriorityTag,
    ProductTag,
    Productdocument,
)


''' All serializers '''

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
        fields = '__all__'


class ArchitectureTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchitectureTag
        fields = '__all__'


class RequirementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requirement
        fields = '__all__'


class PrioritySerializer(serializers.ModelSerializer):
    class Meta:
        model = Priority
        fields = '__all__'


class RequirementPrioritySerializer(serializers.ModelSerializer):
    class Meta:
        model = RequirementPriority
        fields = '__all__'


class RequirementPriorityTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = RequirementPriorityTag
        fields = '__all__'



class ProductTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTag
        fields = '__all__'


class ProductdocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Productdocument
        fields = '__all__'



class ArchitectureDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchitectureDocument
        fields = '__all__'
