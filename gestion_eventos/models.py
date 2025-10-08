from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
 
 # Create your models here.
class Guia(models.Model):
    """
    Representa una guía de envío en la base de datos.
    """
    # Asumiendo que el usuario que crea la guía es el propietario.
    owner = models.ForeignKey('Usuario', on_delete=models.CASCADE, related_name='guides', verbose_name="Propietario")
    trackingNumber = models.CharField(max_length=15, unique=True, verbose_name="Número de Rastreo")
    origin = models.CharField(max_length=100, verbose_name="Origen")
    destination = models.CharField(max_length=100, verbose_name="Destino")
    createdAt = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updatedAt = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    currentStatus = models.CharField(max_length=20, verbose_name="Estatus Actual")

    class Meta:
        db_table = 'Guide'
        verbose_name = 'Guía'
        verbose_name_plural = 'Guías'

    def __str__(self):
        return self.trackingNumber

class Estatus(models.Model):
    """
    Representa el historial de estatus de una guía de envío.
    """
    guide = models.ForeignKey(Guia, on_delete=models.CASCADE, related_name='history', verbose_name="Guía")
    status = models.CharField(max_length=20, verbose_name="Estatus")
    timestamp = models.DateTimeField(default=timezone.now, verbose_name="Fecha y Hora")
    updatedBy = models.CharField(max_length=20, verbose_name="Actualizado por")

    class Meta:
        db_table = 'StatusHistory'
        verbose_name = 'Historial de Estatus'
        verbose_name_plural = 'Historiales de Estatus'

    def __str__(self):
        return f'{self.guide.trackingNumber} - {self.status}'

class Usuario(AbstractUser):
    """
    Representa un usuario en la base de datos, extendiendo el modelo de Django.
    """
    # Puedes añadir campos adicionales aquí si lo necesitas en el futuro.
    # El modelo AbstractUser ya incluye: username, first_name, last_name, email, password, etc.

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.username