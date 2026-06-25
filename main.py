from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def ejecutar_sistema():
    # 1. Instanciar el servicio principal del restaurante
    mi_restaurante = Restaurante("El Rinconcito Gourmet")

    # 2. Crear objetos de tipo Producto incluyendo los nuevos campos (int y bool)
    # Parámetros: nombre, precio, categoria, cantidad_stock, disponible
    producto_uno = Producto("Ceviche Mixto", 14.50, "Plato Fuerte", 30, True)
    producto_dos = Producto("Jugo de Naranjilla", 2.25, "Bebida", 50, True)
    producto_tres = Producto("Tarta de Manzana", 4.00, "Postre", 0, False)

    # 3. Crear objetos de tipo Cliente incluyendo el nuevo campo bool
    # Parámetros: cedula, nombre, mesa_asignada, tiene_reserva
    cliente_uno = Cliente("1723456789", "Samuel Andrade", 4, True)
    cliente_dos = Cliente("0912345678", "Gabriela López", 12, False)

    # 4. Agregar los objetos creados a las listas del servicio principal
    mi_restaurante.agregar_producto(producto_uno)
    mi_restaurante.agregar_producto(producto_dos)
    mi_restaurante.agregar_producto(producto_tres)

    mi_restaurante.registrar_cliente(cliente_uno)
    mi_restaurante.registrar_cliente(cliente_dos)

    # 5. Mostrar la información en consola de manera organizada
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    ejecutar_sistema()