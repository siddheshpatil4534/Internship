from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'book_name', 'author_name', 'price', 'published_year', 'publisher')
    list_filter = ('publisher',)
    search_fields = ('book_name', 'author_name')