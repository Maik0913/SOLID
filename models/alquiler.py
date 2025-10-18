from datetime import date

class Alquiler:
    def __init__(self, libro, cantidad, fecha_devolucion):
        self.libro = libro
        self.fecha_alquiler = date.today()
        self.fecha_devolucion = fecha_devolucion
        self.total_a_pagar = libro.valor_alquiler * cantidad