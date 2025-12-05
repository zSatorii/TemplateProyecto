from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # App monitoreo (principal)
    path('', include('monitoreo.urls')),
    
    # Usuarios y autenticación
    path('usuarios/', include('usuarios.urls')),
    
    # Integraciones
    path('integraciones/', include('integraciones.urls')),
]

