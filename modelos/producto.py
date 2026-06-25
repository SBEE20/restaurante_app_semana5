class Producto:
    """Clase que representa un producto disponible en el restaurante."""

    def __init__(self, nombre: str, precio: float, categoria: str, cantidad_stock: int, disponible: bool):
        # Inicialización de los atributos con anotaciones de tipo explícitas (Semana 5)
        self.nombre: str = nombre
        self.precio: float = precio
        self.categoria: str = categoria  # Ejemplo: 'Entrada', 'Plato Fuerte', 'Bebida'
        self.cantidad_stock: int = cantidad_stock  # Tipo int requerido
        self.disponible: bool = disponible        # Tipo bool requerido

    def __str__(self) -> str:
        # Representación en texto del objeto Producto mejorada
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.categoria}] {self.nombre} - ${self.precio:.2f} | Stock: {self.cantidad_stock} | ({estado})"