from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'has_image')
    search_fields = ('title', 'content', 'author__username')
    list_filter = ('created_at', 'author')
    readonly_fields = ('created_at', 'updated_at')
    
    def has_image(self, obj):
        return bool(obj.image)
    has_image.boolean = True
    has_image.short_description = 'Has Image'
