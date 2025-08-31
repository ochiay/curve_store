from django.contrib import admin

from .models import Source, Tag

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    list_filter = ['name']
    search_fields = ['name']
    ordering = ['name']

#admin.site.register(Curve)

@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'author', 'created_at', 'updated_at']
    list_filter = ['owner', 'author', 'created_at', 'updated_at', 'tags']
    