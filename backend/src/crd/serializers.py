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
)


''' All serializers '''
""" 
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



class ArchitectureDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchitectureDocument
        fields = '__all__'
 """


from rest_framework import serializers
from rest_framework.response import Response
from .models import (
    Product, Architecture, RequirementPriority, 
    Tag, Document, Priority,
    ProductTag, RequirementProduct, RequirementPriorityTag,
    ArchitectureTag, ArchitectureDocument
)


class ProductSerializer(serializers.ModelSerializer):
    tags = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    requirements = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'tags', 'requirements']
    
    # Create method to create Product object in the database (Including Join table)
    def create(self, validated_data):
        tag_ids = validated_data.pop('tags', [])
        requirements = validated_data.pop('requirements', [])
        
        name = validated_data.get('name')
        description = validated_data.get('description')
        
        # Create product
        product = Product.objects.create(
            name=name,
            description=description if description else None
        )
        
        # Handle tags
        if tag_ids:
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    ProductTag.objects.create(product=product, tag=tag)
                except Tag.DoesNotExist:
                    pass
        
        # Handle requirements - YOUR EXACT LOGIC
        if requirements:
            for requirement_id in requirements:
                try:
                    requirement = RequirementPriority.objects.get(id=requirement_id)
                    RequirementProduct.objects.create(product=product, requirement=requirement)
                except RequirementPriority.DoesNotExist:
                    pass
        
        return product
    
    # Update method to update Product object in the database (Including Join table)
    def update(self, instance, validated_data):
        tag_ids = validated_data.pop('tags', None)
        requirements = validated_data.pop('requirements', None)
        
        # Update basic fields
        if 'name' in validated_data:
            instance.name = validated_data['name']
        if 'description' in validated_data:
            instance.description = validated_data['description']
        
        instance.save()
        
        # Replace tags if provided
        if tag_ids is not None:
            ProductTag.objects.filter(product=instance).delete()
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    ProductTag.objects.create(product=instance, tag=tag)
                except Tag.DoesNotExist:
                    pass
        
        # Replace requirements if provided
        if requirements is not None:
            RequirementProduct.objects.filter(product=instance).delete()
            for requirement_id in requirements:
                try:
                    requirement = RequirementPriority.objects.get(id=requirement_id)
                    RequirementProduct.objects.create(product=instance, requirement=requirement)
                except RequirementPriority.DoesNotExist:
                    pass
        
        return instance


class RequirementSerializer(serializers.ModelSerializer):
    groupId = serializers.IntegerField(required=False, allow_null=True)
    importance = serializers.CharField(write_only=True, required=True)
    products = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    tags = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    architecture = serializers.IntegerField(required=False, allow_null=True, write_only=True)
    
    
    class Meta:
        model = RequirementPriority
        fields = ['id','groupId', 'importance', 'title', 'description', 'architecture', 'products', 'tags']
    
    # Create method to create RequirementPriority object in the database (Including Join tables)
    def create(self, validated_data):
        importance = validated_data.pop('importance')
        product_ids = validated_data.pop('products', [])
        tag_ids = validated_data.pop('tags', [])
        group_id = validated_data.pop('groupId', None)
        architecture_id = validated_data.pop('architecture', None)
        
        title = validated_data.get('title', 'untitled')
        description = validated_data.get('description')
        
        importance_validation = ['must', 'should', 'could']
        
        # Validate required fields
        if not importance:
            raise serializers.ValidationError({'importance': 'Importance is required'})
        
        if importance.lower() not in importance_validation:
            raise serializers.ValidationError({'importance': 'Invalid importance value'})
         
        # There can only max 3 requirements with same group id
        if group_id is not None:
            count = RequirementProduct.objects.filter(group_id=group_id).count()
            if count >= 3:
                raise serializers.ValidationError({'groupId': 'Maximum of 3 requirements allowed with the same groupId'})

        try:
            importance = importance.lower()
            importance_obj = Priority.objects.get(name=importance)
        except Priority.DoesNotExist:
            raise serializers.ValidationError({'importance': 'Importance not found'})
        
        # Handle optional architecture
        architecture = None
        if architecture_id:
            try:
                architecture = Architecture.objects.get(id=architecture_id)
            except Architecture.DoesNotExist:
                raise serializers.ValidationError({'architecture': 'Architecture not found'})
        
        # Create the requirement
        requirement = RequirementPriority.objects.create(
            priority=importance_obj,
            title=title,
            description=description if description else None,
            architecture=architecture
        )
        
        
        # Handle products
        if product_ids:
            for product_id in product_ids:
                try:
                    product = Product.objects.get(id=product_id)
                    RequirementProduct.objects.create(
                        product=product,
                        requirement=requirement,
                        group_id=group_id if group_id is not None else None
                    )
                except Product.DoesNotExist:
                    pass
        
        # Handle tags - YOUR EXACT LOGIC
        if tag_ids:
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    RequirementPriorityTag.objects.create(
                        tag=tag,
                        requirementPriority=requirement
                    )
                except Tag.DoesNotExist:
                    pass
        
        return requirement
    
    # Update method to update RequirementPriority object in the database (Including Join tables)
    def update(self, instance, validated_data):

        importance = validated_data.pop('importance', None)
        product_ids = validated_data.pop('products', None)
        tag_ids = validated_data.pop('tags', None)
        architecture_id = validated_data.pop('architecture', None)
        group_id = validated_data.pop('groupId', None)
        # Update importance
        if importance:
            try:
                priority = Priority.objects.get(name=importance.lower())
                instance.priority = priority
            except Priority.DoesNotExist:
                raise serializers.ValidationError({'importance': 'Importance not found'})
        
        # Update basic fields
        if 'title' in validated_data:
            instance.title = validated_data['title']
        if 'description' in validated_data:
            instance.description = validated_data['description']

        # Update architecture
        if architecture_id is not None:
            if architecture_id:
                try:
                    architecture = Architecture.objects.get(id=architecture_id)
                    instance.architecture = architecture
                except Architecture.DoesNotExist:
                    raise serializers.ValidationError({'architecture': 'Architecture not found'})
            else:
                instance.architecture = None
        
        instance.save()
        
        # Replace products if provided
        if product_ids is not None:
            RequirementProduct.objects.filter(requirement=instance).delete()
            for product_id in product_ids:
                try:
                    product = Product.objects.get(id=product_id)
                    RequirementProduct.objects.create(
                        product=product,
                        requirement=instance,
                        group_id=group_id if group_id is not None else None
                    )
                except Product.DoesNotExist:
                    pass
        
        # Replace tags if provided
        if tag_ids is not None:
            RequirementPriorityTag.objects.filter(requirementPriority=instance).delete()
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    RequirementPriorityTag.objects.create(
                        tag=tag,
                        requirementPriority=instance
                    )
                except Tag.DoesNotExist:
                    pass
        
        return instance

# For creating and updating Architecture with (Including Join tables)
class ArchitectureSerializer(serializers.ModelSerializer):
    tags = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    documents = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    requirementIds = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )
    
    class Meta:
        model = Architecture
        fields = ['id', 'name', 'description', 'tags', 'documents', 'requirementIds']
    
    def create(self, validated_data):
        tag_ids = validated_data.pop('tags', [])
        document_ids = validated_data.pop('documents', [])
        requirement_ids = validated_data.pop('requirementIds', [])
        
        name = validated_data.get('name')
        description = validated_data.get('description')
        
        if not name:
            raise serializers.ValidationError({'name': 'Name is required'})
        
        # Create Architecture
        architecture = Architecture.objects.create(
            name=name,
            description=description if description else None
        )
        
        # Handle tags if provided
        if tag_ids:
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    ArchitectureTag.objects.create(architecture=architecture, tag=tag)
                except Tag.DoesNotExist:
                    pass
        
        # Handle documents if provided
        if document_ids:
            for doc_id in document_ids:
                try:
                    document = Document.objects.get(id=doc_id)
                    ArchitectureDocument.objects.create(architecture=architecture, document=document)
                except Document.DoesNotExist:
                    pass
        
        # Handle requirements if provided
        if requirement_ids:
            for req_id in requirement_ids:
                try:
                    requirement = RequirementPriority.objects.get(id=req_id)
                    requirement.architecture = architecture
                    requirement.save()
                except RequirementPriority.DoesNotExist:
                    pass
        
        return architecture
    
    def update(self, instance, validated_data):
        tag_ids = validated_data.pop('tags', None)
        document_ids = validated_data.pop('attachments', None)
        requirement_ids = validated_data.pop('requirementIds', None)
        
        # Update basic fields
        if 'name' in validated_data:
            instance.name = validated_data['name']
        if 'description' in validated_data:
            instance.description = validated_data['description']
        
        instance.save()
        
        # Replace tags if provided
        if tag_ids is not None:
            ArchitectureTag.objects.filter(architecture=instance).delete()
            for tag_id in tag_ids:
                try:
                    tag = Tag.objects.get(id=tag_id)
                    ArchitectureTag.objects.create(architecture=instance, tag=tag)
                except Tag.DoesNotExist:
                    pass # Handle error
        
        # Replace documents if provided
        if document_ids is not None:
            ArchitectureDocument.objects.filter(architecture=instance).delete()
            for doc_id in document_ids:
                try:
                    document = Document.objects.get(id=doc_id)
                    ArchitectureDocument.objects.create(architecture=instance, document=document)
                except Document.DoesNotExist:
                    pass
        
        # Replace requirements if provided
        if requirement_ids is not None:
            # Clear old architecture references
            RequirementPriority.objects.filter(architecture=instance).update(architecture=None)
            # Set new ones
            for req_id in requirement_ids:
                try:
                    requirement = RequirementPriority.objects.get(id=req_id)
                    requirement.architecture = instance
                    requirement.save()
                except RequirementPriority.DoesNotExist:
                    pass
        
        return instance