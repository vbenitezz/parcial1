from django.shortcuts import render, redirect
from .forms import VueloForm
from .models import Vuelo
from django.db.models import Count, Avg

# Create your views here.

def mostrar_enlaces(request):
    return render(request, 'mostrar_enlaces.html')
def registrar_vuelos(request):
    if request.method == 'POST':
        form = VueloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_vuelos')
    else:
        form = VueloForm()
    return render(request, 'registrar_vuelos.html', {'form': form})
def listar_vuelos(request):
    vuelos = Vuelo.objects.all().order_by('precio')
    return render(request, 'listar_vuelos.html', {'vuelos': vuelos})
def estad_vuelos(request):
    cuenta_nacional = Vuelo.objects.filter(type=Vuelo.nacional).count()
    cuenta_internacional = Vuelo.objects.filter(type=Vuelo.internacional).count()
    precio_promedio_nacionales = Vuelo.objects.filter(type=Vuelo.nacional).aggregate(Avg('precio'))['price__avg'] or 0

    estad = {
        'cuenta_nacional': cuenta_nacional,
        'international_count': cuenta_internacional,
        'precio_promedio_nacionales': precio_promedio_nacionales,
    }
    return render(request, 'estad_vuelos.html', estad)