from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from .models import SeccionContenido, PaginaDetalle

class HomeView(ListView):
    """Vista para la página de inicio que muestra todas las secciones"""
    model = SeccionContenido
    template_name = 'paginas/home.html'
    context_object_name = 'secciones'
    
    def get_queryset(self):
        return SeccionContenido.objects.filter(activa=True).order_by('orden')


def pagina_detalle_view(request, slug):
    """Vista para mostrar una página de detalle personalizada"""
    pagina = get_object_or_404(PaginaDetalle, slug=slug, activa=True)
    
    context = {
        'pagina': pagina,
    }
    
    return render(request, 'paginas/pagina_detalle.html', context)