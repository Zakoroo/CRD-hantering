"""Django admin interface configuration for CRD models.

Registers Product, Tag, and Requirement models with the Django admin site
to enable CRUD operations through the admin dashboard.
"""

from django.contrib import admin
from .models import *

# Register models for admin interface access
admin.site.register(Product)
admin.site.register(Tag)
admin.site.register(Requirement)
