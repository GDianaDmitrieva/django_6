from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.db.models import Count

from .models import Category, Location, Post, User

admin.site.unregister(User)


@admin.action(description='Опубликовать выбранные', permissions=['change'])
def publish_selected(modeladmin, request, queryset):
    updated = queryset.update(is_published=True)
    modeladmin.message_user(request, f'Опубликовано объектов — {updated}.')


@admin.action(
    description='Снять выбранные с публикации', permissions=['change'],
)
def unpublish_selected(modeladmin, request, queryset):
    updated = queryset.update(is_published=False)
    modeladmin.message_user(request, f'Скрыто объектов — {updated}.')


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active')
    list_display_links = ('username', 'id')

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.annotate(_posts_count=Count('posts'))

    @admin.display(
        description='Постов у пользователя', ordering='_posts_count',
    )
    def posts_count(self, obj):
        return obj._posts_count


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    list_per_page = 20
    actions = (publish_selected, unpublish_selected)
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    actions = (publish_selected, unpublish_selected)
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    actions = (publish_selected, unpublish_selected)
    empty_value_display = '-пусто-'
