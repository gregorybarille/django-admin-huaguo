from django.contrib import admin

from .models import Author, Book, Review, Tag


class BookInline(admin.TabularInline):
    model = Book
    extra = 1
    fields = ["title", "slug", "genre", "price", "in_stock"]
    prepopulated_fields = {"slug": ["title"]}


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "born"]
    search_fields = ["name"]
    inlines = [BookInline]


class ReviewInline(admin.StackedInline):
    model = Review
    extra = 1
    fieldsets = [(None, {"fields": ["reviewer", "rating", "comment", "published"]})]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "genre", "price", "in_stock", "published"]
    list_filter = ["genre", "in_stock", "author"]
    list_editable = ["price"]
    search_fields = ["title"]
    date_hierarchy = "published"
    list_per_page = 15
    prepopulated_fields = {"slug": ["title"]}
    filter_horizontal = ["tags"]
    inlines = [ReviewInline]
    fieldsets = [
        (None, {"fields": ["title", "slug", "author", "genre"]}),
        ("Details", {"fields": ["summary", "price", "in_stock", "published", "tags"]}),
        ("Advanced", {"fields": [], "classes": ["collapse"], "description": "Nothing here yet."}),
    ]


admin.site.register(Tag)
