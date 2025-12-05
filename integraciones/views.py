from django.shortcuts import render
from .models import ApiClima


def api_clima_list(request):
    servicios = ApiClima.objects.all()
    return render(request, 'integraciones/api_clima_list.html', {'servicios': servicios})
