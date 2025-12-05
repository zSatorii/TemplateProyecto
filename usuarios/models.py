from django.db import models


class Rol(models.Model):
    """Modelo para almacenar los roles disponibles en el sistema"""
    
    ROLES_CHOICES = [
        ('ADMINISTRADOR', 'Administrador'),
        ('USUARIO', 'Usuario'),
    ]
    
    nombre = models.CharField(
        max_length=30,
        choices=ROLES_CHOICES,
        unique=True
    )
    descripcion = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Rol"
        verbose_name_plural = "Roles"
    
    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    """Modelo para almacenar los usuarios del sistema"""
    
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(
        max_length=50,
        help_text="Nombre del operario (Usuario)"
    )
    apellido = models.CharField(
        max_length=50,
        help_text="Apellido del operario (Usuario)"
    )
    rol = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT,
        help_text="Rol que tiene el usuario"
    )
    usuario = models.CharField(
        max_length=50,
        unique=True,
        help_text="Nombre del usuario con el que ingresa"
    )
    contraseña = models.CharField(
        max_length=255,
        help_text="Contraseña con la que se ingresa"
    )
    correo_electronico = models.EmailField(
        max_length=70,
        unique=True,
        help_text="Correo que posee el usuario"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.usuario})"
