from django.contrib import admin
from .models import Author, Category, Book, Post, Comment, Student, Course, Enrollment

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "body", "created_at")
    inlines = [CommentInline]
    search_fields = ("title", "body")
    list_filter = ("created_at",)
    ordering = ("-created_at",)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'get_category_names_list')
    list_filter = ('categories', 'published_date')
    search_fields = ('title', 'author__name')
    filter_horizontal = ('categories',)

    @admin.display(description='Categories')
    def get_category_names_list(self, obj):
        return obj.get_category_names()
