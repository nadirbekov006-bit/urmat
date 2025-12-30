from django.contrib import admin
from .models import *

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'birth_date')
    search_fields = ('first_name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_year')
    list_filter = ('author', 'publication_year')
    search_fields = ('title',)


class YourModelAdmin(admin.ModelAdmin):

    def get_autor(self, obj):
        return obj.author.name
    get_autor.short_description = "Авторы"


@admin.register(Tools)
class ToolsAdmin(admin.ModelAdmin):
    list_display = ('nickname', 'full_name')
    filter_horizontal = ('books',)
