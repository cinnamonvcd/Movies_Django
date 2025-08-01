from django.db import models

class Genero(models.Model):
    genNombre = models.CharField(max_length=50,unique=True) 
#cuando una clase tiene algo dnetro d elos parentesis es porque hereda de models.Model
#los id no se ponen porque django los crea automaticamente
    def __str__(self):
        return self.genNombre

class Pelicula(models.Model):
    pelCodigo = models.CharField(max_length=10, unique=True)
    pelTitulo = models.CharField(max_length=50)
    pelProtagonista = models.CharField(max_length=50)
    pelDuracion = models.IntegerField()
    pelResumen = models.CharField(max_length=2000)
    pelFoto = models.ImageField(upload_to=f"fotos/", null=True, blank=True)
    pelGenero = models.ForeignKey(Genero, on_delete=models.PROTECT)
    
    def __str__(self):
        return self.pelTitulo
    
  

  