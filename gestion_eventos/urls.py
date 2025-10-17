"""
URL configuration for gestion_eventos project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from gestion_eventos.views import GuiaViewSet

# Mapeo de las acciones del ViewSet a las vistas individuales.
guia_list = GuiaViewSet.as_view({'get': 'list'})
guia_create = GuiaViewSet.as_view({'post': 'create'})
guia_detail = GuiaViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})

urlpatterns = [
    path('admin/', admin.site.urls),
    # URLs para la API de Guías
    path('api/crear-guia/', guia_create, name='crear-guia'),
    path('api/actualizar-guia/<int:pk>/', guia_detail, name='actualizar-guia'),
    path('api/obtener-guia/<int:pk>/', guia_detail, name='obtener-guia'),
    path('api/eliminar-guia/<int:pk>/', guia_detail, name='eliminar-guia'),
    path('api/guias/', guia_list, name='listar-guias'), # Endpoint adicional para listar todas las guías del usuario
]
