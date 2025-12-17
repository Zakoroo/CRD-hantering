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


class Architecture(TaggedEntity):
    pass


class Product(TaggedEntity):
    pass


class Requirement(TaggedEntity):
    pass


class RequirementGroup(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='requirement_groups')
    must = models.ForeignKey(Requirement, on_delete=models.SET_NULL, null=True, blank=True, related_name='as_must')
    should = models.ForeignKey(Requirement, on_delete=models.SET_NULL, null=True, blank=True, related_name='as_should')
    could = models.ForeignKey(Requirement, on_delete=models.SET_NULL, null=True, blank=True, related_name='as_could')
    
    def __str__(self):
        m = self.must.title if self.must else "-"
        s = self.should.title if self.should else "-"
        c = self.could.title if self.could else "-"
        return f"{self.product.title} Row: {m}; {s}; {c};"
