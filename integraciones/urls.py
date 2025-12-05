from django.urls import path
from . import views

app_name = 'integraciones'

urlpatterns = [
    path('api-clima/', views.api_clima_list, name='api_clima_list'),
]
