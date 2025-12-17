from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Document)
admin.site.register(Product)
admin.site.register(Architecture)
admin.site.register(Tag)
admin.site.register(Requirement)
