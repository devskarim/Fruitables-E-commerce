from django.contrib import admin
from .models import ProductDetail, Category, Review


admin.site.register([Category, Review]) 

@admin.register(ProductDetail)
class ProductAdmin(admin.ModelAdmin): 
	list_display  = ['name']
	list_display_links = ['name']
	prepopulated_fields = {'slug': ('name',)}