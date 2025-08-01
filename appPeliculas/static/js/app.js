  function eliminarPelicula(id) {
    Swal.fire({
      title: '¿Está usted seguro de querer eliminar la Película?',
      icon: 'warning',
      showCancelButton: true,
      confirmButtonColor: '#4f46e5', // Botón "SI" (azul)
      cancelButtonColor: '#dc3545',  // Botón "NO" (rojo)
      confirmButtonText: 'SI',
      cancelButtonText: 'NO',
      customClass: {
        popup: 'text-center'
      }
    }).then((result) => {
      if (result.isConfirmed) {
        window.location.href = "/eliminarPelicula/" + id + "/";
      }
    });
  }