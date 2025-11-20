from django.contrib import admin
from .models import Project, Feedback, Tag

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at', 'tags')
    search_fields = ('title', 'description', 'author__username')
    filter_horizontal = ('tags',)

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('project', 'author', 'is_public', 'created_at')
    list_filter = ('is_public', 'created_at')
    search_fields = ('project__title', 'author__username', 'message')