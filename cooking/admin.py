from django.contrib import admin
from .models import Category, Post, Comment
import os
from django.conf import settings
from django.utils.html import format_html

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'watched', 'is_published', 'category', 'created_at', 'updated_at', 'display_image' )
    list_display_links = ('id','title', 'category')
    list_editable = ('is_published',)
    readonly_fields = ('watched',)
    list_filter = ('is_published', 'category')
    
    def display_image(self, obj):
        if obj.photo and os.path.exists(os.path.join(settings.MEDIA_ROOT, str(obj.photo))):
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.photo.url)
        return "Нет фото"

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    readonly_fields = ('post','user','text')
     
