class FacturaView:
    def mostrar_factura(self, alquiler):
        if alquiler != None:
            print("\n=== FACTURA DE ALQUILER ===")
            print(f"Libro: {alquiler.libro.titulo}")
            print(f"Fecha de Alquiler: {alquiler.fecha_alquiler}")
            print(f"Fecha de Devolución: {alquiler.fecha_devolucion}")
            print(f"Total a Pagar: ${alquiler.total_a_pagar:.2f}")
        else:
            print("No se pudo generar la factura. El alquiler no fue exitoso.")