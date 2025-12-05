from django.urls import path
from . import views

app_name = 'monitoreo'

urlpatterns = [
    # Dashboard principal
    path('', views.dashboard, name='dashboard'),
    
    # CRUD Sensores
    path('sensores/', views.sensor_list, name='sensor_list'),
    path('sensores/crear/', views.sensor_create, name='sensor_create'),
    path('sensores/<int:pk>/', views.sensor_update, name='sensor_update'),
    path('sensores/<int:pk>/eliminar/', views.sensor_delete, name='sensor_delete'),
    
    # CRUD Zonas
    path('zonas/', views.zona_list, name='zona_list'),
    path('zonas/crear/', views.zona_create, name='zona_create'),
    path('zonas/<int:pk>/', views.zona_update, name='zona_update'),
    path('zonas/<int:pk>/eliminar/', views.zona_delete, name='zona_delete'),
]
