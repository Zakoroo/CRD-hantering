from django.db import models


class Tags(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    category = models.CharField(max_length=100, blank=True)
    meta_data = models.JSONField(default=dict, blank=True)


    def __str__(self):
        return self.name


class Products(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Architectures(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class product_mustTags(models.Model):
    prod_id = models.ForeignKey(Products, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('prod_id', 'tag')


class product_shouldTags(models.Model):
    prod_id = models.ForeignKey(Products, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('prod_id', 'tag')



class products_couldTags(models.Model):
    prod_id = models.ForeignKey(Products, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('prod_id', 'tag')



class Architecture_tags(models.Model):
    arch_id = models.ForeignKey(Architectures, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tags, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('arch_id', 'tag')