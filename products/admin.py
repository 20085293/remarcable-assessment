from django.contrib import admin

# Register your models here.
from .models import Product, Tag, Category

admin.site.register([Product, Tag, Category])

