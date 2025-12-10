from django.db import models

class Tag(models.Model):
    name = models.CharField(max_length=255, unique=True)
    color = models.CharField(max_length=7)
    deleted = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Architecture(models.Model):
    name = models.CharField(max_length=255, unique=True)
    deleted = models.BooleanField(default=False)
    #Text field here?

    def __str__(self):
        return self.name

class Document(models.Model):
    name = models.CharField(max_length=255, unique=True)
    data = models.FileField(upload_to='documents/')
    

class Priority(models.Model):
    name = models.CharField(max_length=255, unique=True)  # must, should, could

    def __str__(self):
        return self.name


class Requirement(models.Model):
    name = models.CharField(max_length=255, unique=True)
    deleted = models.BooleanField(default=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class RequirementPriority(models.Model):
    
    requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE)
    priority = models.ForeignKey(Priority, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    architecture = models.ForeignKey(Architecture, on_delete=models.CASCADE, null=True, blank=True)
    
    class Meta:
        unique_together = ('requirement', 'priority')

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


class Productdocument(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    document = models.ForeignKey(Document, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('product', 'document')

    
# Architecture related stuff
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

