# Tarea Semana 2 - Programación Orientada a Objetos
# Estudiante: Ariel Alejandro Álvarez Chauca


class Mascota:
    """Representa una mascota del mundo real."""

    def __init__(self, nombre, especie, edad):
        # Atributos
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Métodos
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        if self.especie == "Perro":
            print(f"{self.nombre} dice: ¡Guau!")
        elif self.especie == "Gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")

    def cumplir_anios(self):
        self.edad += 1
        print(f"¡{self.nombre} cumplió años! Ahora tiene {self.edad}.")


# Creación de dos objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Uso de los métodos
for mascota in (mascota1, mascota2):
    print("-" * 30)
    mascota.mostrar_informacion()
    mascota.hacer_sonido()

print("-" * 30)
mascota1.cumplir_anios()