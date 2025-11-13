from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=0)
    imagen = models.ImageField(upload_to='productos/')
    porciones = models.CharField(max_length=50)
    categorias = models.ManyToManyField(Categoria)
    ingredientes = models.TextField()

    def __str__(self):
        return self.nombre
