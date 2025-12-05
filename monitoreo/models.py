from django.db import models
import uuid

class Zona(models.Model):
    """Modelo para almacenar las zonas de monitoreo"""
    
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(
        max_length=30,
        unique=True,
        help_text="Nombre de la zona"
    )
    descripcion = models.CharField(
        max_length=50,
        help_text="Descripción de la zona"
    )
    coordenadas = models.CharField(
        max_length=100,
        help_text="Coordenadas de la zona (ej: 4.5136° N, 74.0817° W)"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Zona"
        verbose_name_plural = "Zonas"
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Sensor(models.Model):
    """Modelo para almacenar la información de los sensores"""
    
    id = models.AutoField(primary_key=True)
    tipo_sensor = models.CharField(
        max_length=30,
        help_text="Tipo del sensor que se usa"
    )
    modelo = models.CharField(
        max_length=50,
        help_text="Modelo del sensor que se utiliza"
    )
    zona = models.ForeignKey(
        Zona,
        on_delete=models.CASCADE,
        related_name='sensores',
        help_text="Zona donde está ubicado el sensor"
    )
    estado = models.BooleanField(
        default=True,
        help_text="Estado del sensor (Activo/Inactivo)"
    )
    fecha_instalacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Sensor"
        verbose_name_plural = "Sensores"
        ordering = ['-fecha_instalacion']
    
    def __str__(self):
        return f"{self.tipo_sensor} - {self.modelo} (Zona: {self.zona.nombre})"


class Lectura(models.Model):
    """Modelo para almacenar las lecturas de los sensores"""
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text="Id único de la lectura"
    )
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name='lecturas',
        help_text="Sensor que realizó la lectura"
    )
    fecha_hora = models.DateTimeField(
        auto_now_add=True,
        help_text="Fecha y hora de la lectura"
    )
    valor_humedad = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Valor de humedad que detecta el sensor (%)"
    )
    valor_temperatura = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Valor de la temperatura que detecta el sensor (°C)"
    )
    
    class Meta:
        verbose_name = "Lectura"
        verbose_name_plural = "Lecturas"
        ordering = ['-fecha_hora']
        indexes = [
            models.Index(fields=['sensor', '-fecha_hora']),
            models.Index(fields=['-fecha_hora']),
        ]
    
    def __str__(self):
        return f"Lectura {self.sensor.tipo_sensor} - {self.fecha_hora}"
