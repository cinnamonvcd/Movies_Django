"""
URL configuration for GestionPeliculas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from appPeliculas import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('inicio/', views.inicio),  # Ruta para la vista de inicio
    path('agregarGenero/',views.agregarGenero),  # Ruta para agregar género
    path('vistaAgregarGenero/', views.vistaAgregarGenero),  # Ruta para mostrar el formulario de agregar género
    path('listarGeneros/', views.listarGeneros),  # Ruta para listar géneros
    path('listarPeliculas/', views.listarPeliculas),  # Ruta para listar películas
    path('vistaAgregarPelicula/', views.vistaAgregarPelicula),  # Ruta para mostrar el formulario de agregar película
    path('agregarPelicula/', views.agregarPelicula),  # Ruta para agregar película
    path('consultarPelicula/<int:id>/', views.consultarPeliculaPorId),  # Ruta para consultar película por ID
    path('actualizarPelicula/', views.actualizarPelicula),  # Ruta para actualizar película
    path('eliminarPelicula/<int:id>/', views.eliminarPelicula),  # Ruta para eliminar película
   ]

if settings.DEBUG:
    urlpatterns+= static(settings.MEDIA_URL,
                         document_root=settings.MEDIA_ROOT)