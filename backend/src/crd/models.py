from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=255, unique=True)
    color = models.CharField(max_length=7)
    
    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True, blank=True)
    def __str__(self):
        return self.name


class Architecture(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class Document(models.Model):
    name = models.CharField(max_length=255, unique=True)
    data = models.FileField(upload_to='documents/')
    

class Priority(models.Model):
    name = models.CharField(max_length=255, unique=True)  # must, should, could

    def __str__(self):
        return self.name


class RequirementPriority(models.Model):

    priority = models.ForeignKey(Priority, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, default='untitled')
    description = models.TextField(null=True, blank=True)
    architecture = models.ForeignKey(Architecture, on_delete=models.CASCADE, null=True, blank=True)


# New table for Many to many relation betw prod n req
class RequirementProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    requirement = models.ForeignKey(RequirementPriority,on_delete=models.CASCADE)
    group_id = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = ('requirement', 'group_id')


class Requirement(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    def __str__(self):
        return

class RequirementPriorityTag(models.Model):
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    requirementPriority = models.ForeignKey(RequirementPriority, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('tag', 'requirementPriority')
    

class ProductTag(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('product', 'tag')

class RequirementPriorityDocument(models.Model):
    requirementPriority = models.ForeignKey(RequirementPriority, on_delete=models.CASCADE)
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    
    
    class Meta:
        unique_together = ('requirementPriority', 'document')


class ArchitectureTag(models.Model):
    architecture = models.ForeignKey(Architecture, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('architecture', 'tag')


class ArchitectureDocument(models.Model):
    architecture = models.ForeignKey(Architecture, on_delete=models.CASCADE)
    document = models.ForeignKey(Document,on_delete=models.CASCADE)

    class Meta:
        unique_together = ("architecture","document")