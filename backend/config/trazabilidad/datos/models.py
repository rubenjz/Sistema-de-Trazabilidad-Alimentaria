from django.db import models

class Lote(models.Model):
    producto = models.CharField(max_length=100)
    origen = models.CharField(max_length=200)
    fecha_cosecha = models.DateField()

    class Meta:
        app_label = "trazabilidad"


class Transformacion(models.Model):
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=100)
    fecha = models.DateField()
    resultado = models.CharField(max_length=200)

    class Meta:
        app_label = "trazabilidad"


class Logistica(models.Model):
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    temperatura = models.DecimalField(max_digits=5, decimal_places=2)
    fecha_entrega = models.DateField()

    class Meta:
        app_label = "trazabilidad"
