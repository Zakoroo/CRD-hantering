from django.contrib import admin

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

# Register your models here.
admin.site.register(Document)
admin.site.register(Product)
admin.site.register(Architecture)
admin.site.register(ArchitectureTag)
admin.site.register(ArchitectureDocument)
admin.site.register(Tag)
admin.site.register(Priority)
admin.site.register(Requirement)
admin.site.register(RequirementPriority)
admin.site.register(RequirementPriorityTag)
admin.site.register(ProductTag)
admin.site.register(Productdocument)