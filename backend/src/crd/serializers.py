from django.db.models import Max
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
    """Manage read/write transformations for requirements and their relations."""

    tagsIds = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Tag.objects.all(), source='tags', required=False
    )
    productIds = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Product.objects.all(), source='products', required=False
    )
    attachments = serializers.CharField(
        required=False, allow_blank=True, allow_null=True
    )

    architectureIds = serializers.SerializerMethodField()
    requirementIds = serializers.SerializerMethodField()

    class Meta:
        model = Requirement
        fields = [
            'id',
            'groupId',
            'importance',
            'title',
            'description',
            'tagsIds',
            'attachments',
            'productIds',
            'architectureIds',
            'requirementIds',
        ]

    def get_architectureIds(self, obj):
        return [obj.parent.id] if obj.parent else []

    def get_requirementIds(self, obj):
        children = obj.requirement_set.all()
        return [c.id for c in children]

    def create(self, validated_data):
        # Get importance from the incoming data
        importance = validated_data.get('importance', 'MUST')

        if importance == 'MUST':
            max_val = Requirement.objects.aggregate(Max('groupId'))['groupId__max']
            new_id = (max_val or 0) + 1
            validated_data['groupId'] = new_id

        # Fail-safe
        elif importance in ['SHOULD', 'COULD']:
            group_id = validated_data.get('groupId')

            # Make sure groupId is provided
            if not group_id:
                raise serializers.ValidationError(
                    {'groupId': 'groupId is required for SHOULD or COULD requirements.'}
                )

            # Fetch all group requirements
            requirement_group = Requirement.objects.all().filter(groupId=group_id)

            if not requirement_group.filter(importance='MUST').exists() :
                raise serializers.ValidationError(
                    {'importance': f'No MUST requirement exists for the groupId={group_id}.'}
                )
            
            if requirement_group.filter(importance=importance).exists():
                 raise serializers.ValidationError(
                    {'importance': f'A requirement with the same importance ({importance}) already exist.'}
                )

        elif importance == 'ARCHITECTURE':
            validated_data['groupId'] = None

        # Extract special fields from raw input
        arch_ids = self.initial_data.get('architectureIds', [])
        req_ids = self.initial_data.get('requirementIds', [])

        instance = super().create(validated_data)

        # Handle Parent
        if arch_ids and len(arch_ids) > 0:
            instance.parent_id = arch_ids[0]
            instance.save()

        # Handle Children
        if req_ids:
            Requirement.objects.filter(id__in=req_ids).update(parent=instance)

        return instance

    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)

        arch_ids = self.initial_data.get('architectureIds')
        req_ids = self.initial_data.get('requirementIds')

        # 1. Update Parent
        if arch_ids is not None:
            if len(arch_ids) > 0:
                target_id = arch_ids[0]
                try:
                    new_parent = Requirement.objects.get(id=target_id)
                    instance.parent = new_parent
                except Requirement.DoesNotExist:
                    print(f'Warning: Architecture ID {target_id} does not exist.')
            else:
                instance.parent = None
            instance.save()

        # 2. Update Children (Sync)
        if req_ids is not None:
            # Unlink removed children
            instance.requirement_set.exclude(id__in=req_ids).update(parent=None)
            # Link added children
            Requirement.objects.filter(id__in=req_ids).update(parent=instance)

        return instance
