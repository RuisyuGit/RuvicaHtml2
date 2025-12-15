from django.db import models
from django.utils.text import slugify

class PaginaDetalle(models.Model):
    """Modelo para páginas de detalle personalizables"""
    titulo = models.CharField(max_length=200, verbose_name="Título de la página")
    slug = models.SlugField(unique=True, blank=True, verbose_name="URL de la página")
    contenido = models.TextField(
        blank=True,
        verbose_name="Contenido de la página",
        help_text="Escribe aquí el contenido que se mostrará en esta página"
    )
    activa = models.BooleanField(default=True, verbose_name="¿Página activa?")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Página de detalle"
        verbose_name_plural = "Páginas de detalle"
        ordering = ['titulo']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return f"/pagina/{self.slug}/"


class SeccionContenido(models.Model):
    """Modelo para cada sección de contenido que usa la plantilla"""
    
    ALINEACION_CHOICES = [
        ('izquierda', 'Izquierda'),
        ('derecha', 'Derecha'),
    ]
    
    TIPO_MEDIA_CHOICES = [
        ('imagen', 'Imagen'),
        ('iframe', 'Iframe (Código embed)'),
        ('ninguno', 'Sin imagen/iframe'),
    ]

    # Contenido básico
    titulo = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(unique=True, blank=True, verbose_name="URL de la sección")
    descripcion = models.TextField(verbose_name="Descripción")
    max_caracteres_descripcion = models.IntegerField(
        default=300, 
        verbose_name="Máximo de caracteres antes de 'leer más'"
    )
    
    # Página de detalle opcional
    pagina_detalle = models.ForeignKey(
        PaginaDetalle,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Página de detalle (opcional)",
        help_text="Selecciona una página existente o déjalo vacío para crear una automática"
    )
    
    # Media (imagen o iframe)
    tipo_media = models.CharField(
        max_length=10,
        choices=TIPO_MEDIA_CHOICES,
        default='imagen',
        verbose_name="Tipo de contenido multimedia"
    )
    imagen = models.ImageField(
        upload_to='secciones/imagenes/',
        blank=True,
        null=True,
        verbose_name="Imagen"
    )
    iframe_codigo = models.TextField(
        blank=True,
        verbose_name="Código iframe (solo la URL o el código completo)"
    )
    
    # Tamaños de media
    ancho_media = models.IntegerField(
        default=900,
        verbose_name="Ancho de imagen/iframe (px)"
    )
    alto_media = models.IntegerField(
        default=600,
        verbose_name="Alto de imagen/iframe (px)"
    )
    
    # Configuración de layout
    alineacion = models.CharField(
        max_length=10,
        choices=ALINEACION_CHOICES,
        default='izquierda',
        verbose_name="Alineación del contenido"
    )
    
    # Configuración de espaciado del contenido
    padding_derecho_contenido = models.IntegerField(
        default=450,
        verbose_name="Padding derecho del contenido (px)",
        help_text="Espacio desde el contenido hasta el borde derecho del rectángulo. A mayor valor, más espacio para la imagen."
    )
    
    # Posición de la imagen/iframe
    offset_horizontal_media = models.IntegerField(
        default=50,
        verbose_name="Separación horizontal de la imagen (px)",
        help_text="Píxeles de separación entre el rectángulo blanco y la imagen (hacia la derecha o izquierda según alineación)"
    )
    offset_vertical_media = models.IntegerField(
        default=-50,
        verbose_name="Separación vertical de la imagen (px)",
        help_text="Píxeles hacia arriba (valores negativos) o abajo (valores positivos) desde el borde superior del rectángulo"
    )
    
    # Botón
    mostrar_boton = models.BooleanField(default=True, verbose_name="¿Mostrar botón?")
    texto_boton = models.CharField(
        max_length=50,
        default="Leer más",
        verbose_name="Texto del botón"
    )
    color_boton = models.CharField(
        max_length=7,
        default="#5F1F15",
        verbose_name="Color del botón (HEX)"
    )
    
    # Estilo
    color_triangulo = models.CharField(
        max_length=7,
        default="#D7E5BE",
        verbose_name="Color del triángulo de fondo (HEX)"
    )
    
    # Control
    activa = models.BooleanField(default=True, verbose_name="¿Sección activa?")
    orden = models.IntegerField(default=0, verbose_name="Orden en la página de inicio")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sección de contenido"
        verbose_name_plural = "Secciones de contenido"
        ordering = ['orden', 'titulo']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    def get_url_detalle(self):
        """Retorna la URL de detalle de la sección"""
        if self.pagina_detalle:
            return self.pagina_detalle.get_absolute_url()
        return f"/seccion/{self.slug}/"

    def tiene_leer_mas(self):
        """Verifica si la descripción excede el máximo de caracteres"""
        return len(self.descripcion) > self.max_caracteres_descripcion