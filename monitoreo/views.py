from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Avg, Q
from .models import Sensor, Zona, Lectura


# DASHBOARD
def dashboard(request):
    promedio_humedad = Lectura.objects.aggregate(Avg('valor_humedad'))['valor_humedad__avg'] or 0
    promedio_temperatura = Lectura.objects.aggregate(Avg('valor_temperatura'))['valor_temperatura__avg'] or 0

    sensores_activos = Sensor.objects.filter(estado=True).count()
    total_sensores = Sensor.objects.count()

    # Alertas por humedad fuera de rango (ajusta rangos a tu gusto)
    lecturas_alerta = Lectura.objects.filter(
        Q(valor_humedad__lt=20) | Q(valor_humedad__gt=80)
    )
    alertas = lecturas_alerta.count()

    # Filtros por zona / sensor
    zona_id = request.GET.get('zona')
    sensor_id = request.GET.get('sensor')

    lecturas = Lectura.objects.select_related('sensor', 'sensor__zona').order_by('-fecha_hora')

    if zona_id:
        lecturas = lecturas.filter(sensor__zona_id=zona_id)
    if sensor_id:
        lecturas = lecturas.filter(sensor_id=sensor_id)

    lecturas = lecturas[:50]

    zonas = Zona.objects.all()
    sensores = Sensor.objects.select_related('zona')

    context = {
        'promedio_humedad': promedio_humedad,
        'promedio_temperatura': promedio_temperatura,
        'sensores_activos': sensores_activos,
        'total_sensores': total_sensores,
        'alertas': alertas,
        'lecturas': lecturas,
        'zonas': zonas,
        'sensores': sensores,
    }
    return render(request, 'monitoreo/dashboard.html', context)


# SENSORES
def sensor_list(request):
    sensores = Sensor.objects.select_related('zona').all()
    return render(request, 'monitoreo/sensor_list.html', {'sensores': sensores})


def sensor_create(request):
    zonas = Zona.objects.all()

    if request.method == 'POST':
        tipo_sensor = request.POST.get('tipo_sensor')
        modelo = request.POST.get('modelo')
        zona_id = request.POST.get('zona')
        estado = request.POST.get('estado') == 'on'

        if tipo_sensor and modelo and zona_id:
            zona = get_object_or_404(Zona, pk=zona_id)
            Sensor.objects.create(
                tipo_sensor=tipo_sensor,
                modelo=modelo,
                zona=zona,
                estado=estado
            )
            return redirect('monitoreo:sensor_list')

    return render(request, 'monitoreo/sensor_form.html', {'zonas': zonas})


def sensor_update(request, pk):
    sensor = get_object_or_404(Sensor, pk=pk)
    zonas = Zona.objects.all()

    if request.method == 'POST':
        sensor.tipo_sensor = request.POST.get('tipo_sensor')
        sensor.modelo = request.POST.get('modelo')
        zona_id = request.POST.get('zona')
        sensor.estado = request.POST.get('estado') == 'on'

        if zona_id:
            sensor.zona = get_object_or_404(Zona, pk=zona_id)

        sensor.save()
        return redirect('monitoreo:sensor_list')

    context = {
        'sensor': sensor,
        'zonas': zonas,
    }
    return render(request, 'monitoreo/sensor_form.html', context)


def sensor_delete(request, pk):
    sensor = get_object_or_404(Sensor, pk=pk)
    if request.method == 'POST':
        sensor.delete()
        return redirect('monitoreo:sensor_list')
    return render(request, 'monitoreo/sensor_confirm_delete.html', {'sensor': sensor})


# ZONAS
def zona_list(request):
    zonas = Zona.objects.all()
    return render(request, 'monitoreo/zona_list.html', {'zonas': zonas})


def zona_create(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        coordenadas = request.POST.get('coordenadas')

        if nombre:
            Zona.objects.create(
                nombre=nombre,
                descripcion=descripcion or '',
                coordenadas=coordenadas or ''
            )
            return redirect('monitoreo:zona_list')

    return render(request, 'monitoreo/zona_form.html')


def zona_update(request, pk):
    zona = get_object_or_404(Zona, pk=pk)

    if request.method == 'POST':
        zona.nombre = request.POST.get('nombre')
        zona.descripcion = request.POST.get('descripcion')
        zona.coordenadas = request.POST.get('coordenadas')
        zona.save()
        return redirect('monitoreo:zona_list')

    return render(request, 'monitoreo/zona_form.html', {'zona': zona})


def zona_delete(request, pk):
    zona = get_object_or_404(Zona, pk=pk)
    if request.method == 'POST':
        zona.delete()
        return redirect('monitoreo:zona_list')
    return render(request, 'monitoreo/zona_confirm_delete.html', {'zona': zona})
