from repository.libros import Stock_Libros
from controllers.libros import LibrosController
from controllers.alquiler import AlquilerController
from views.factura import FacturaView
from views.libros import LibrosListView

def main():
    libros_repository = Stock_Libros()
    libros_controller = LibrosController(libros_repository)
    libros = libros_controller.listar_libros()
    libros_view = LibrosListView(libros)
    libros_view.imprimir_listado()
    alquiler_controller = AlquilerController(libros_repository)
    alquiler = alquiler_controller.alquilar_libro("El Principito", 1, "2025-12-31")
    factura_view = FacturaView()
    factura_view.mostrar_factura(alquiler)
    libros_view.imprimir_listado()

if __name__ == "__main__":
    main()