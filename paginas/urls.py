from django.urls import path
from . import views

app_name = 'paginas'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('pagina/<slug:slug>/', views.pagina_detalle_view, name='pagina_detalle'),
]