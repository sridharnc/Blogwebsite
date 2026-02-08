from django.contrib import admin
from .models import Category,Blog
# Register your models here.
class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields={'Slug':('title',)}
    list_display=('title','Category','author','is_featured','status')
    search_fields=('id','title','Category__Category_name','status')
    
admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)

