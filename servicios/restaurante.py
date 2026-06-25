from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase de servicio que administra la gestión global del restaurante."""

    def __init__(self, nombre: str):
        # Atributos con anotaciones de tipo explícitas (Requisito Semana 5)
        self.nombre: str = nombre
        self.menu_productos: list[Producto] = []      # Lista como tipo compuesto especificado
        self.clientes_actuales: list[Cliente] = []    # Lista como tipo compuesto especificado

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un nuevo producto al menú del restaurante."""
        self.menu_productos.append(producto)
        print(f"✔ Producto '{producto.nombre}' agregado al menú.")

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra la llegada de un cliente al restaurante."""
        self.clientes_actuales.append(cliente)
        print(f"✔ Cliente '{cliente.nombre}' registrado en la mesa {cliente.mesa_asignada}.")

    def mostrar_menu(self) -> None:
        """Muestra de forma organizada todos los productos del menú."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.menu_productos:
            print("El menú está vacío.")
        for prod in self.menu_productos:
            print(prod)

    def mostrar_clientes(self) -> None:
        """Muestra de forma organizada los clientes atendidos actualmente."""
        print(f"\n--- CLIENTES EN {self.nombre.upper()} ---")
        if not self.clientes_actuales:
            print("No hay clientes registrados en este momento.")
        for cli in self.clientes_actuales:
            print(cli)