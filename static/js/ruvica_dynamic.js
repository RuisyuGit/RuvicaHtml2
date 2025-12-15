/* Ajustar alturas dinámicamente para cada sección */
function ajustarAlturasSeccion(seccionWrapper) {
    const rectangulo = seccionWrapper.querySelector('.rectangulo-blanco');
    const contenido = seccionWrapper.querySelector('.contenido');
    const triangulo = seccionWrapper.querySelector('.triangulo-plantilla');
    const wrapper = seccionWrapper.querySelector('.triangulo-wrapper');
    const mediaContainer = seccionWrapper.querySelector('.media-container-independiente');

    if (!rectangulo || !contenido || !triangulo || !wrapper) return;

    // Calcular altura del contenido
    const alturaContenido = contenido.scrollHeight;
    const nuevaAlturaRectangulo = Math.max(600, alturaContenido + 120);
    
    // Ajustar altura del rectángulo
    rectangulo.style.minHeight = nuevaAlturaRectangulo + 'px';

    // Calcular altura necesaria para el wrapper considerando la imagen
    let alturaMaxima = nuevaAlturaRectangulo + 120;
    
    if (mediaContainer) {
        const mediaHeight = mediaContainer.offsetHeight;
        const mediaTop = parseInt(mediaContainer.style.top) || 0;
        const mediaTotalHeight = mediaHeight + Math.abs(mediaTop);
        alturaMaxima = Math.max(alturaMaxima, mediaTotalHeight + 120);
    }
    
    triangulo.style.height = alturaMaxima + 'px';
    wrapper.style.minHeight = alturaMaxima + 'px';
}

/* Ajustar todas las secciones al cargar */
function ajustarTodasLasSecciones() {
    const secciones = document.querySelectorAll('.seccion-wrapper');
    secciones.forEach(seccion => {
        ajustarAlturasSeccion(seccion);
    });
}

/* Inicializar cuando el DOM esté listo */
window.addEventListener('DOMContentLoaded', function() {
    ajustarTodasLasSecciones();
});

/* Reajustar al cambiar el tamaño de la ventana */
let resizeTimer;
window.addEventListener('resize', function() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(ajustarTodasLasSecciones, 250);
});

/* Reajustar cuando las imágenes se carguen */
window.addEventListener('load', function() {
    ajustarTodasLasSecciones();
});