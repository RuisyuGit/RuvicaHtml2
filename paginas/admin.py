from django.contrib import admin
from django.utils.html import format_html
from .models import SeccionContenido, PaginaDetalle

@admin.register(PaginaDetalle)
class PaginaDetalleAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'slug', 'activa', 'fecha_modificacion']
    list_filter = ['activa', 'fecha_creacion']
    search_fields = ['titulo', 'contenido']
    prepopulated_fields = {'slug': ('titulo',)}
    
    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'slug')
        }),
        ('Contenido', {
            'fields': ('contenido',),
            'description': 'Escribe el contenido que quieres mostrar en esta página. Puedes dejarlo en blanco y editarlo más tarde.'
        }),
        ('Control', {
            'fields': ('activa',)
        }),
    )


@admin.register(SeccionContenido)
class SeccionContenidoAdmin(admin.ModelAdmin):
    list_display = [
        'titulo', 
        'orden', 
        'alineacion', 
        'tipo_media',
        'preview_color_triangulo',
        'preview_color_boton',
        'activa'
    ]
    list_filter = ['activa', 'alineacion', 'tipo_media']
    search_fields = ['titulo', 'descripcion']
    prepopulated_fields = {'slug': ('titulo',)}
    
    fieldsets = (
        ('Contenido básico', {
            'fields': ('titulo', 'slug', 'descripcion', 'max_caracteres_descripcion')
        }),
        ('Página de destino', {
            'fields': ('pagina_detalle',),
            'description': 'Selecciona una página de detalle existente a la que redirigir el botón y "leer más"'
        }),
        ('Contenido multimedia', {
            'fields': ('tipo_media', 'imagen', 'iframe_codigo', 'ancho_media', 'alto_media'),
            'description': 'Si seleccionas "Imagen", sube una imagen. Si seleccionas "Iframe", pega el código embed. Ajusta el tamaño con ancho y alto.'
        }),
        ('Diseño y estilo', {
            'fields': (
                'alineacion', 
                'color_triangulo', 
                'padding_derecho_contenido',
                ('offset_horizontal_media', 'offset_vertical_media')
            ),
            'description': 'El padding derecho ajusta el ancho del rectángulo. Los offsets posicionan la imagen de forma independiente.'
        }),
        ('Botón de acción', {
            'fields': ('mostrar_boton', 'texto_boton', 'color_boton')
        }),
        ('Control', {
            'fields': ('orden', 'activa'),
            'description': 'El orden determina la posición en la página de inicio (menor número = más arriba)'
        }),
    )

    def preview_color_triangulo(self, obj):
        return format_html(
            '<div style="width: 30px; height: 30px; background-color: {}; border: 1px solid #ccc;"></div>',
            obj.color_triangulo
        )
    preview_color_triangulo.short_description = 'Color triángulo'

    def preview_color_boton(self, obj):
        if obj.mostrar_boton:
            return format_html(
                '<div style="width: 30px; height: 30px; background-color: {}; border: 1px solid #ccc;"></div>',
                obj.color_boton
            )
        return format_html('<span style="color: #999;">-</span>')
    preview_color_boton.short_description = 'Color botón'

    class Media:
        css = {
            'all': ('admin/css/color_picker.css',)
        }
        js = ('admin/js/color_picker.js',)