from django.shortcuts import render
from appPeliculas.models import Genero, Pelicula
from django.views.decorators.csrf import csrf_exempt
from django.db import Error
from django.http import JsonResponse
import os
from django.conf import settings
from django.shortcuts import render, redirect


def inicio(request):
    return render(request, "inicio.html")

def vistaAgregarGenero(request):
    # aqui se va a agregar el genero
    # se va a recibir el nombre del genero desde el formulario
    return render(request, "frmAgregarGenero.html")

@csrf_exempt
def agregarGenero(request):
    # aqui se va a agregar el genero
    # se va a recibir el nombre del genero desde el formulario
    try:
        nombre = request.POST['txtNombre']
        genero = Genero(genNombre=nombre)
        genero.save()
        mensaje = "Genero agregado correctamente"
        
    except Error as e:
        mensaje = str(e)   
        
    retorno= {"mensaje": mensaje}
    #return JsonResponse(retorno)
    # este retorno se va a enviar al formulario
    
    return render(request, "frmAgregarGenero.html",retorno)
    
def listarGeneros(request):
    # aqui se va a listar los generos
    generos = Genero.objects.all().values()
    print(generos)
    retorno = {"generos": list(generos)}
    return JsonResponse(retorno, content_type='application/json')


def agregarPelicula(request):
    # aqui se va a agregar la pelicula
    # se va a recibir el codigo, titulo, protagonista, duracion, resumen, foto y genero desde el formulario
    try:
        codigo = request.POST['txtCodigo']
        titulo = request.POST['txtTitulo']
        protagonista = request.POST['txtProtagonista']
        duracion = int(request.POST['txtDuracion'])
        resumen = request.POST['txtResumen']
        foto = request.FILES['fileFoto']
        idGenero = int(request.POST['cbGenero'])
        genero = Genero.objects.get(pk=idGenero)
        #crear objeto pelicula
        pelicula = Pelicula(
            pelCodigo=codigo,
            pelTitulo=titulo,
            pelProtagonista=protagonista,
            pelDuracion=duracion,
            pelResumen=resumen,
            pelFoto=foto,
            pelGenero=genero
        )
        pelicula.save()
        mensaje = "Pelicula agregada correctamente"
    except Error as e:
        mensaje = str(e)
    retorno = {"mensaje": mensaje,'idPelicula': pelicula.id}
    #return JsonResponse(retorno)
    return render(request, "agregarPelicula.html", retorno)

def listarPeliculas(request):
    # aqui se va a listar las peliculas
    peliculas = Pelicula.objects.all()
    print(peliculas)
    retorno = {"peliculas": peliculas}
    return render(request, "listarPeliculas.html", retorno)

def vistaAgregarPelicula(request):
    # aqui se va a mostrar el formulario para agregar pelicula
    generos = Genero.objects.all()
    retorno = {"generos": generos}
    return render(request, "agregarPelicula.html", retorno)

def consultarPeliculaPorId(request, id):
    # aqui se va a consultar la pelicula por id
        pelicula = Pelicula.objects.get(pk=id)
        generos = Genero.objects.all()
        retorno = {"pelicula": pelicula, "generos": generos}
        return render(request, "actualizarPelicula.html", retorno)
    
def actualizarPelicula(request):
    try:
        idPelicula = request.POST['idPelicula']
        # obtener la película a partir de su id
        peliculaActualizar = Pelicula.objects.get(pk=idPelicula)

        # actualizar los campos
        peliculaActualizar.pelCodigo = request.POST['txtCodigo']
        peliculaActualizar.pelTitulo = request.POST['txtTitulo']
        peliculaActualizar.pelProtagonista = request.POST['txtProtagonista']
        peliculaActualizar.pelDuracion = request.POST['txtDuracion']
        peliculaActualizar.pelResumen = request.POST['txtResumen']
        idGenero = request.POST['cbGenero']
        
        # obtener el objeto Género a partir de su id
        genero = Genero.objects.get(pk=idGenero)
        peliculaActualizar.pelGenero = genero

        foto = request.FILES.get('fileFoto')

        # si han enviado foto se actualiza el campo
        if foto:
            # primero eliminamos la foto existente
            os.remove(os.path.join(settings.MEDIA_ROOT + "/" + str(peliculaActualizar.pelFoto)))
            # actualizamos con la nueva foto
            peliculaActualizar.pelFoto = foto

        # actualizar la película en la base de datos
        peliculaActualizar.save()
        mensaje = "Película Actualizada"
    except Error as error:
        mensaje = str(error)

    retorno = {"mensaje": mensaje}
   #return JsonResponse(retorno)
    return redirect('/listarPeliculas')


def eliminarPelicula(request, id):
    try:
        peliculaAEliminar = Pelicula.objects.get(pk=id)
        # eliminar la foto del sistema de archivos
        peliculaAEliminar.delete()
        mensaje = "Película eliminada correctamente"
    except Error as error:
        mensaje = str(error)
    retorno = {"mensaje": mensaje}
    #return JsonResponse(retorno)
    return redirect('/listarPeliculas' )
  