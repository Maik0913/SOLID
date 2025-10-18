class LibrosListView:
    def __init__(self, libros):
        self.libros = libros

    def imprimir_listado(self):
        print("\n=== LISTADO DE LIBROS ===")
        for libro in self.libros:
            print(f"Nombre: {libro.titulo}, Valor de Alquiler: ${libro.valor_alquiler:.2f}, cantidad disponible: {libro.libros_disponibles}")
