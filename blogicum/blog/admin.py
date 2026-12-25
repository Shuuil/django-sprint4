from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.db.models import Count

from core.constants import POSTS_BY_PAGE
from .models import Category, Location, Post, User

admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active')
    list_display_links = ('username', 'id')

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _posts_count=Count('posts')
        )

    @admin.display(description='Постов у пользователя', ordering='_posts_count')
    def posts_count(self, obj):
        return obj._posts_count


class PublishedAdmin(admin.ModelAdmin):
    actions = ('publish', 'unpublish')

    @admin.action(description='Опубликовать выбранные записи')
    def publish(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description='Снять выбранные записи с публикации')
    def unpublish(self, request, queryset):
        queryset.update(is_published=False)


@admin.register(Post)
class PostAdmin(PublishedAdmin):
    list_per_page = POSTS_BY_PAGE
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(PublishedAdmin):
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(PublishedAdmin):
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'
