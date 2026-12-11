from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, unique = True)

    def __str__(self):
            return self.name

class Tag(models.Model):
    name = models.CharField(max_length=100, unique = True)
    
    def __str__(self):
            return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()    
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    tags = models.ManyToManyField(Tag, blank = True)

    def __str__(self):
            return self.name
