from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=255, unique=True)
    color = models.CharField(max_length=7)
    
    def __str__(self):
        return self.name


class Document(models.Model):
    name = models.CharField(max_length=255, unique=True)
    data = models.FileField(upload_to='documents/')

    def __str__(self):
        return self.name


class TaggedEntity(models.Model):
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    attachments = models.ManyToManyField(Document, blank=True)

    class Meta:
        abstract = True
    
    def __str__(self):
        return self.title


class Product(TaggedEntity):
    pass


class Requirement(TaggedEntity):
    IMPORTANCE_CHOICES = [
        ('MUST', 'Must'),
        ('SHOULD', 'Should'),
        ('COULD', 'Could'),
        ('ARCHITECTURE', 'Architecture'),
    ]

    importance = models.CharField(max_length=20, choices=IMPORTANCE_CHOICES, default='MUST')
    products = models.ManyToManyField(Product, related_name='requirement', blank=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)
    groupId = models.IntegerField(null=True, blank=True)
