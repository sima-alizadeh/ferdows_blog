from django.contrib import admin
from .models import*

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display=('name','family','mobile')
    list_filter=('family','name')
    search_fields=('family',)
    prepopulated_fields={'slug':('name','family')}


@admin.register(BlogGroup)
class BlogGroupAdmin(admin.ModelAdmin):
    list_display=('title_group',)


@admin.register(Blog)
class Blog(admin.ModelAdmin):
    list_display=('title','short_text','keywords','create_at','status','views_count')
    list_filter=('title','status')
    search_fields=('title',)
    prepopulated_fields={'slug':('title','author')}


@admin.register(BlogGallery)
class BlogGallery(admin.ModelAdmin):
    list_display=('image_name',)
