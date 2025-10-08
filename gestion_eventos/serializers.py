from rest_framework import serializers
from .models import Guia, Usuario

class GuiaSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo Guia.

    Convierte las instancias de Guia a formato JSON y viceversa.
    El campo 'owner' es de solo lectura y se asignará automáticamente
    al usuario que realiza la solicitud.
    """
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Guia
        fields = [
            'id', 'trackingNumber', 'origin', 'destination', 
            'currentStatus', 'createdAt', 'updatedAt', 'owner'
        ]
        read_only_fields = ['createdAt', 'updatedAt']