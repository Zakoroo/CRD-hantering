from django.db import models


class Categories(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Tags(models.Model):
    name = models.CharField(max_length=255, unique=True)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    deleted = models.BooleanField(default=False)
    meta_data = models.JSONField(default=dict, blank=True)


    def __str__(self):
        return self.name

class Types(models.Model):
    name = models.CharField(max_length=255, unique=True)  # must, should, could

    def __str__(self):
        return self.name


class Products(models.Model):
    name = models.CharField(max_length=255, unique=True)
    meta_data = models.JSONField(default=dict, blank=True)
    def __str__(self):
        return self.name


class Architectures(models.Model):
    name = models.CharField(max_length=255, unique=True)
    meta_data = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return self.name


class Product_requirements(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    architecture = models.ForeignKey(Architectures, on_delete=models.CASCADE)
    type = models.ForeignKey(Types, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('product', 'architecture')


class Product_tags(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('product', 'tag')

class Architecture_tags(models.Model):
    architecture = models.ForeignKey(Architectures, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('architecture', 'tag')