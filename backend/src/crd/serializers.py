"""Serializers used to translate between Django models and API payloads."""

from rest_framework import serializers
from .models import *


class TagSerializer(serializers.ModelSerializer):
    """Expose a tag with its primary key and name."""
    class Meta:
        model = Tag
        fields = [
            'id',
            'name',
        ]


class ProductSerializer(serializers.ModelSerializer):
    """Expose a product with its primary key and title."""
    class Meta:
        model = Product
        fields = [
            'id',
            'title',
        ]


class RequirementSerializer(serializers.ModelSerializer):
    """Manage read/write transformations for requirements and their relations."""

    # --- Incoming ID fields (JSON -> model relations) ---
    tagsIds = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        source='tags',
        required=False
    )

    productIds = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        source='products',
        required=False
    )

    # --- Derived/read-only fields (model -> JSON) ---
    architectureIds = serializers.SerializerMethodField()
    requirementIds = serializers.SerializerMethodField()
    attachments = serializers.SerializerMethodField()

    class Meta:
        model = Requirement
        fields = [
            'id',
            'groupId',
            'importance',
            'title',
            'description',
            'tagsIds',      # Array of IDs
            'attachments',  # String filename
            'productIds',   # Array of IDs
            'architectureIds',
            'requirementIds'
        ]

    def get_attachments(self, obj):
        """Return a comma-separated list of attachment names, or None if none exist."""
        if not obj.attachments.exists():
            return None
        return ','.join([attachment.name for attachment in obj.attachments.all()])

    def get_architectureIds(self, obj):
        """Return the parent architecture ID as a single-element list for frontend parity."""
        return [obj.parent.id] if obj.parent else []

    def get_requirementIds(self, obj):
        """Return IDs of child requirements linked via the default reverse relation."""
        children = obj.requirement_set.all()
        return [c.id for c in children]
    
    def create(self, validated_data):
        """Create a requirement and wire up parent/child relations from raw IDs."""
        # Step 1: pull relation IDs from initial_data (SerializerMethodFields are absent)
        arch_ids = self.initial_data.get('architectureIds', [])
        req_ids = self.initial_data.get('requirementIds', [])
        
        # Step 2: create the base requirement record
        instance = super().create(validated_data)

        # Step 3: assign parent architecture if provided
        if arch_ids and len(arch_ids) > 0:
            instance.parent_id = arch_ids[0]
            instance.save()

        # Step 4: attach child requirements to this architecture
        if req_ids:
            Requirement.objects.filter(id__in=req_ids).update(parent=instance)

        return instance

    def update(self, instance, validated_data):
        """Update a requirement and refresh its parent/child links from raw IDs."""
        # Step 1: update standard fields
        instance = super().update(instance, validated_data)

        # Step 2: pull relation IDs from the raw payload
        arch_ids = self.initial_data.get('architectureIds')
        req_ids = self.initial_data.get('requirementIds')

        # Step 3: sync parent architecture
        if arch_ids is not None:
            if len(arch_ids) > 0:
                instance.parent_id = arch_ids[0]
            else:
                instance.parent = None  # Clear parent if empty list sent
            instance.save()

        # Step 4: sync child requirements
        if req_ids is not None:
            Requirement.objects.filter(id__in=req_ids).update(parent=instance)

        return instance


    



