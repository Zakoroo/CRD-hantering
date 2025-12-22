"""Django app configuration for the CRD application.

Defines the CRD app's configuration including the default auto-generated
primary key field type (BigAutoField for better scalability).
"""

from django.apps import AppConfig


class ApiConfig(AppConfig):
    """App configuration for CRD (Conditional Requirement Document)."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'crd'
