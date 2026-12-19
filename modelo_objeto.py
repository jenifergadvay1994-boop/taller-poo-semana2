class ProductoBotanico:
    """Representa un producto natural del mundo real en un catálogo."""

    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje: float) -> float:
        """Aplica un descuento porcentual y actualiza el precio."""
        if not (0 <= porcentaje <= 100):
            raise ValueError("El porcentaje debe estar entre 0 y 100.")
        factor = 1 - (porcentaje / 100)
        self.precio = round(self.precio * factor, 2)
        return self.precio

    def vender(self, cantidad: int) -> str:
        """Registra una venta si hay stock suficiente."""
        if cantidad <= 0:
            return "La cantidad a vender debe ser mayor que cero."
        if cantidad > self.stock:
            return f"Stock insuficiente para {self.nombre}. Disponible: {self.stock}."
        self.stock -= cantidad
        total = round(self.precio * cantidad, 2)
        return f"Venta registrada: {cantidad} x {self.nombre} = ${total:.2f} (Stock restante: {self.stock})"

    def mostrar_detalle(self) -> str:
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.stock}"


if __name__ == "__main__":
    # Objeto 1
    serum = ProductoBotanico("Serum Hidratante Facial", 24.50, 15)
    # Objeto 2
    tonico = ProductoBotanico("Tónico Botánico Calmante", 16.00, 8)

    print("=== Estado inicial ===")
    print(serum.mostrar_detalle())
    print(tonico.mostrar_detalle())

    print("\n=== Operaciones ===")
    serum.aplicar_descuento(10)
    print(serum.vender(3))
    print(tonico.vender(2))

    print("\n=== Estado final ===")
    print(serum.mostrar_detalle())
    print(tonico.mostrar_detalle())
