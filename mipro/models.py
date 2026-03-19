from django.db import models

class Actividad(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    puntos = models.IntegerField(default=0)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre