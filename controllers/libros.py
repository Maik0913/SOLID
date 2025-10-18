from repository.libros import Stock_Libros

class LibrosController:
    def __init__(self, libros_repo):
        self.libros_repo = libros_repo

    def listar_libros(self):
        return self.libros_repo.obtener_libros()
    
    def obtener_libro_por_nombre(self, nombre):
        libro = self.libros_repo.buscar_libro(nombre)
        if not libro:
            return "No esta Disponible"
        return libro
