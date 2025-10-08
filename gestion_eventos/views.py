from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Guia
from rest_framework import viewsets, permissions
from .serializers import GuiaSerializer


class ProtectedListView(LoginRequiredMixin, ListView):
    """
    Muestra una lista de guías (asumidas como "productos") que pertenecen
    únicamente al usuario que ha iniciado sesión.
    """
    model = Guia
    template_name = 'my_products_list.html'  # Debes crear este template
    context_object_name = 'products'

    def get_queryset(self):
        """
        Sobrescribe el método para devolver solo las guías del usuario actual.
        """
        return Guia.objects.filter(owner=self.request.user)

class GuiaViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite a los usuarios ver, crear, editar y eliminar sus guías.

    - list: Devuelve una lista de las guías del usuario autenticado.
    - create: Crea una nueva guía para el usuario autenticado.
    - retrieve: Devuelve los detalles de una guía específica.
    - update: Actualiza completamente una guía.
    - partial_update: Actualiza parcialmente una guía.
    - destroy: Elimina una guía.
    """
    serializer_class = GuiaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Este viewset solo debe devolver las guías del usuario actualmente autenticado.
        """
        return Guia.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        """Asigna el usuario actual como propietario de la guía al crearla."""
        serializer.save(owner=self.request.user)