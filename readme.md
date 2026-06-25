# Sistema de Gestión de Restaurante - Semana 5

**Estudiante:** Samuel Elias Bonilla Erraez  
**Asignatura:** Programación Orientada a Objetos (POO)  

## Descripción del Sistema
Este proyecto consiste en una aplicación modular en Python diseñada para simular la gestión básica de un restaurante. Permite administrar un menú de productos (platos o bebidas) y el registro de clientes ubicados en sus respectivas mesas. El enfoque principal de esta semana es la correcta aplicación de convenciones de nombres, modularización estricta y el uso de anotaciones de tipo (Type Hinting).

## Estructura del Proyecto (Modular)
El proyecto se organiza bajo la siguiente estructura de carpetas y archivos, cumpliendo con los requisitos de la asignatura:
- `modelos/`: Paquete que contiene las clases que representan las entidades del sistema (`producto.py` y `cliente.py`), incluyendo sus archivos de inicialización `__init__.py`.
- `servicios/`: Paquete que contiene la lógica de control y gestión global (`restaurante.py`), encargado de almacenar y manipular las colecciones de objetos.
- `main.py`: Archivo principal que sirve como punto de arranque del sistema para instanciar objetos y demostrar el funcionamiento del programa.

## Tipos de Datos Aplicados
En este proyecto se evidencia el uso coherente de los tipos de datos requeridos según la naturaleza de sus atributos:
- **`str` (Texto):** Para atributos como el nombre y categoría de los productos, así como la cédula y nombre de los clientes.
- **`int` (Entero):** Utilizado en la cantidad en stock de los productos y el número de mesa asignada a los clientes.
- **`float` (Decimal):** Aplicado estrictamente en el precio de los productos del menú.
- **`bool` (Booleano):** Utilizado para estados lógicos como la disponibilidad de un producto (`True`/`False`) y si el cliente cuenta con una reserva activa.
- **`list` (Tipo compuesto):** Empleado en la clase de servicio `Restaurante` para agrupar y gestionar dinámicamente múltiples objetos de tipo `Producto` y `Cliente`.

## Reflexión sobre Buenas Prácticas en Python Modular
1. **Identificadores Descriptivos y Convenciones:** El uso de normas como `PascalCase` para nombres de clases y `snake_case` para variables, atributos y funciones garantiza la legibilidad del código. Al usar nombres significativos (evitando letras sueltas como `x` o `y`), el código se vuelve autodocumentado, permitiendo que cualquier desarrollador entienda el propósito de una variable a primera vista.
2. **Tipos de Datos Adecuados:** Definir explícitamente los tipos mediante anotaciones (`nombre: str`) previene errores en la manipulación de datos y optimiza la claridad del diseño de software, asegurando que las operaciones matemáticas o lógicas se ejecuten sobre los valores correctos.
3. **Manejo de Listas en Arquitectura Modular:** El uso de colecciones y listas dentro de capas de servicio permite centralizar la información y separar de forma clara la estructura de un objeto (Modelo) de las operaciones que lo gestionan (Servicio). Esto evita el acoplamiento y sienta las bases para un software escalable y fácil de mantener.