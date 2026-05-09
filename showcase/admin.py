from django.contrib import admin
from .models import Author, Book, Review, UserProfile

class BookInline(admin.TabularInline):
    model = Book
    extra = 1
    # Showcase Feature: Inline Models
    # Allows editing related models on the same page.

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date')
    search_fields = ('name',)
    inlines = [BookInline]

@admin.action(description='Mark selected books as $9.99 (Discount)')
def make_cheap(modeladmin, request, queryset):
    # Showcase Feature: Custom Admin Action
    # Bulk update prices efficiently.
    queryset.update(price=9.99)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_date', 'price', 'get_average_rating')
    list_filter = ('publication_date', 'author')
    search_fields = ('title', 'author__name')
    # Showcase Feature: list_select_related
    # Prevents N+1 queries in the admin list view by fetching authors in the same query.
    list_select_related = ('author',)
    actions = [make_cheap]
    
    def get_average_rating(self, obj):
        return f"{obj.average_rating:.1f}"
    get_average_rating.short_description = 'Avg Rating'

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    list_select_related = ('book', 'user')

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'favorite_author', 'website')
    list_select_related = ('user', 'favorite_author')
