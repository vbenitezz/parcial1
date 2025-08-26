from django.urls import path
from .views import *

urlpatterns = [
    path('', mostrar_enlaces),
    path('registrar/', registrar_vuelos, name='registrar_vuelos'),
    path('listar/', listar_vuelos, name='listar_vuelos'),
    path('estad/', estad_vuelos, name='estad_vuelos'),
]