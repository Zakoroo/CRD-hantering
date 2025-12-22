"""Data models for the CRD (Conditional Requirement Document) application.

Defines the core entities: Tag, Product, and Requirement.
Supports hierarchical requirement structures and attachments.
"""

from django.db import models


class Tag(models.Model):
    """Categorical label for organizing requirements and products."""
    name = models.CharField(max_length=255, unique=True)
    color = models.CharField(max_length=7)  # Hex color code (e.g., '#FF5733')

    def __str__(self):
        return self.name


class TaggedEntity(models.Model):
    """Abstract base model for entities that support tags and attachments.
    
    Provides common fields for Product and Requirement entities, enabling
    code reuse and consistent structure across similar models.
    """
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    attachments = models.CharField(max_length=255, null=True, blank=True)  # Comma-separated filenames

    class Meta:
        abstract = True

    def __str__(self):
        return self.title


class Product(TaggedEntity):
    """Represents a software product in the CRD system.
    
    Inherits tagging and description capabilities from TaggedEntity.
    Linked to requirements via many-to-many relationship.
    """
    pass


class Requirement(TaggedEntity):
    """Represents a single requirement linked to products and architectures.
    
    Supports hierarchical structure (parent-child relationships) to organize
    requirements into groups and architecture requirements. Importance levels
    follow MoSCoW prioritization.
    """
    IMPORTANCE_CHOICES = [
        ("MUST", "Must"),       # Critical, non-negotiable
        ("SHOULD", "Should"),   # Important, but negotiable
        ("COULD", "Could"),     # Nice-to-have
        ("ARCHITECTURE", "Architecture"),  # Parent container for requirement groups
    ]

    # Priority level of the requirement (MoSCoW method)
    importance = models.CharField(
        max_length=20, choices=IMPORTANCE_CHOICES, default="MUST"
    )
    
    # Many-to-many relationship to products this requirement applies to
    # An architecture cannot be a child
    # A requirement cannot be a parent
    products = models.ManyToManyField(Product, related_name="requirement", blank=True)
    
    # Self-referential ForeignKey for hierarchical structure (parent requirement)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL)
    
    # Group identifier for organizing related requirements
    groupId = models.IntegerField(null=True, blank=True)
