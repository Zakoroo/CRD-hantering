from django.db import models


class Tags(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(unique=True)
    category = models.CharField(max_length=100, blank=True)
    meta_data = models.JSONField(default=dict, blank=True)


    def __str__(self):
        self.name


class Products(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(unique=True)




class Architectures(models.Model):
    id = models.IntegerField(primary_key=True)




class product_mustTags(models.Model):
    prod_id = models.ForeignKey(Products, primary_key=True)



class product_shouldTags(models.Model):
    prod_id = models.ForeignKey(Products, primary_key=True)




class products_couldTags(models.Model):
    prod_id = models.ForeignKey(Products, primary_key=True)



class Architecture_tags(models.Model):
    arch_id = models.IntegerField(primary_key=True)