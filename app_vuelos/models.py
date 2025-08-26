from django.db import models

# Create your models here.

class Vuelo(models.Model):
    nacional = 'Nacional'
    internacional = 'Internacional'
    tipo_vuelo = [
        (nacional, 'Nacional'),
        (internacional, 'Internacional')
    ]
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=tipo_vuelo)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return self.nombre

    
