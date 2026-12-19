class Automovil:
    """Clase que representa un automóvil del mundo real."""

    def __init__(self, marca, modelo, anio, color):
        # Atributos (mínimo 3 requeridos)
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.encendido = False

    # Método 1: Muestra la información del automóvil
    def mostrar_informacion(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"Automóvil: {self.marca} {self.modelo} ({self.anio})")
        print(f"Color: {self.color} | Estado: {estado}")
        print("-" * 35)

    # Método 2: Enciende el automóvil
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya está encendido.")

    # Método 3 (adicional): Apaga el automóvil
    def apagar(self):
        if self.encendido:
            self.encendido = False
            print(f"El {self.marca} {self.modelo} se ha apagado.")
        else:
            print(f"El {self.marca} {self.modelo} ya está apagado.")


# --- Creación y uso de objetos (mínimo 2 requeridos) ---
if __name__ == "__main__":
    # Objeto 1
    auto1 = Automovil("Toyota", "Corolla", 2022, "Blanco")
    # Objeto 2
    auto2 = Automovil("Chevrolet", "Onix", 2024, "Rojo")

    # Uso de métodos en el Objeto 1
    print("=== Datos del Automóvil 1 ===")
    auto1.mostrar_informacion()
    auto1.encender()
    auto1.mostrar_informacion()

    # Uso de métodos en el Objeto 2
    print("=== Datos del Automóvil 2 ===")
    auto2.mostrar_informacion()
    auto2.encender()
    auto2.apagar()