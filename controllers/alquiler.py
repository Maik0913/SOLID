from models.alquiler import Alquiler
from repository.libros import Stock_Libros      

class AlquilerController:
    def __init__(self, libros_repo):
        self.libros_repo = libros_repo

    def alquilar_libro(self, titulo, cantidad, fecha_devolucion):
        libro = self.libros_repo.buscar_libro(titulo)
        if libro != None:
            reducir_stock = self.libros_repo.reducir_stock(libro, cantidad)
            if reducir_stock == True:
                alquiler = Alquiler(libro, cantidad, fecha_devolucion)
                return alquiler 
            else:
                return None
        else:
            return None