from django.db import models
import uuid
from django.core.validators import URLValidator


class ApiClima(models.Model):
    """Modelo para almacenar la configuración de las APIs de clima"""
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text="Id del API del clima"
    )
    nombre_servicio = models.CharField(
        max_length=30,
        unique=True,
        help_text="Nombre del servicio del clima"
    )
    url = models.URLField(
        max_length=200,
        validators=[URLValidator()],
        help_text="URL de la página del API del clima"
    )
    api_key = models.CharField(
        max_length=255,
        help_text="Clave del API (se recomienda usar variables de entorno)"
    )
    parametros = models.JSONField(
        default=dict,
        blank=True,
        help_text="Parámetros que usa el API (en formato JSON)"
    )
    activo = models.BooleanField(
        default=True,
        help_text="¿Está activo este API?"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "API Clima"
        verbose_name_plural = "APIs Clima"
        ordering = ['nombre_servicio']
    
    def __str__(self):
        return self.nombre_servicio
