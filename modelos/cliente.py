class Cliente:
    """Clase que representa a un cliente en el restaurante."""

    def __init__(self, cedula: str, nombre: str, mesa_asignada: int, tiene_reserva: bool):
        # Atributos con anotaciones de tipo explícitas (Requisito Semana 5)
        self.cedula: str = cedula
        self.nombre: str = nombre
        self.mesa_asignada: int = mesa_asignada
        self.tiene_reserva: bool = tiene_reserva  # Tipo bool requerido

    def __str__(self) -> str:
        # Representación en texto del objeto Cliente
        estado_reserva = "Con Reserva" if self.tiene_reserva else "Sin Reserva"
        return f"Cliente: {self.nombre} (C.I: {self.cedula}) - Mesa: {self.mesa_asignada} | [{estado_reserva}]"