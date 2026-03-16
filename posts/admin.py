from django.contrib import admin
from django.utils.html import format_html

from posts.models import Comment, Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "content",
        "author_link",
    )
    list_filter = (
        "author",
        "created_at",
    )
    search_fields = (
        "title",
        "content",
    )

    def author_link(self, obj):
        url = f"/admin/users/customuser/{obj.author.id}/"  # Замените `app_name` на название вашего приложения
        return format_html("<a href='{}'>{}</a>", url, obj.author)

    author_link.short_description = "Автор"  # Заголовок колонки


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "author",
        "text",
    )
    list_filter = ("author",)
    search_fields = (
        "author",
        "text",
    )
