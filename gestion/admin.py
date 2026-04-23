from django.contrib import admin
from .models import Autor, Libro

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'nacionalidad')
    search_fields = ('nombre', 'correo')

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'isbn', 'autor', 'fecha_publicacion')
    list_filter = ('genero', 'autor')
    search_fields = ('titulo', 'isbn')
