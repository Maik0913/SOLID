from models.libros import Libro

class Stock_Libros:
    def __init__(self):
        self.libros = [
            Libro("El Principito", 13.0, 2),
            Libro("Cien Años de Soledad", 20.0, 3),
            Libro("Don Quijote de la Mancha", 15.0, 5)    
        ]  
    
    def obtener_libros(self):
        return self.libros
    
    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo and libro.libros_disponibles > 0:
                return libro
        return None

    def reducir_stock(self, libro, cantidad):
        if libro.libros_disponibles >= cantidad:
            libro.libros_disponibles -= cantidad
            return True
        else:
            return False
    