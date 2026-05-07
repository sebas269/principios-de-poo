class Personaje:
    def __init__(self, vida, ataque, defensa):
        self.__vida = vida  # Atributo privado
        self.ataque = ataque
        self.defensa = defensa

    @property
    def vida(self):
        return self.__vida

    @vida.setter
    def vida(self, valor):
        # Validación: la vida no puede bajar de 0 ni subir de 100
        if valor < 0: self.__vida = 0
        elif valor > 100: self.__vida = 100
        else: self.__vida = valor

    def atacar(self, objetivo):
        # Este método será sobrescrito por las subclases
        pass

class Guerrero(Personaje):
    def atacar(self, objetivo):
        # Habilidad especial: Ataque con 20% de incremento de daño, luego resta defensa
        daño_base = self.ataque * 1.20
        daño = daño_base - objetivo.defensa
        if daño < 0: daño = 0
        objetivo.vida -= daño
        print(f"¡El Guerrero ataca! Daño: {daño}")

class Mago(Personaje):
    def atacar(self, objetivo):
        # Habilidad especial: Ataque ignora la defensa del oponente
        daño = self.ataque
        objetivo.vida -= daño
        print(f"¡El Mago ataca con magia! Daño: {daño}")

class Arquero(Personaje):
    def atacar(self, objetivo):
        # Habilidad especial: Si ataque > defensa del objetivo, hace el doble de daño
        daño_base = self.ataque - objetivo.defensa
        if daño_base < 0: daño_base = 0
        if self.ataque > objetivo.defensa:
            daño = daño_base * 2
        else:
            daño = daño_base
        objetivo.vida -= daño
        print(f"¡El Arquero dispara! Daño: {daño}")

def crear_personaje(opcion):
    if opcion == 1:
        return Guerrero(100, 30, 20), "Guerrero"
    elif opcion == 2:
        return Mago(80, 40, 10), "Mago"
    elif opcion == 3:
        return Arquero(90, 25, 15), "Arquero"
    else:
        return None, None


def seleccionar_personaje(mensaje):
    while True:
        print(mensaje)
        print("1. Guerrero")
        print("2. Mago")
        print("3. Arquero")
        try:
            seleccion = int(input("Elige una opción (1-3): "))
            if seleccion in (1, 2, 3):
                return seleccion
            print("Opción inválida, intenta de nuevo.")
        except ValueError:
            print("Por favor ingresa un número válido.")


def main():
    print("¡Bienvenido al Guardián del Reino Antiguo!")
    opcion1 = seleccionar_personaje("Selecciona el primer combatiente:")
    opcion2 = seleccionar_personaje("Selecciona el segundo combatiente:")

    personaje1, nombre1 = crear_personaje(opcion1)
    personaje2, nombre2 = crear_personaje(opcion2)

    print(f"Has seleccionado: {nombre1} contra {nombre2}.")
    print(f"Vida inicial de {nombre1}: {personaje1.vida}, Vida inicial de {nombre2}: {personaje2.vida}")

    turno = 0
    while personaje1.vida > 0 and personaje2.vida > 0:
        if turno % 2 == 0:
            print(f"\nTurno {turno + 1}: {nombre1} ataca")
            personaje1.atacar(personaje2)
        else:
            print(f"\nTurno {turno + 1}: {nombre2} ataca")
            personaje2.atacar(personaje1)
        print(f"Vida de {nombre1}: {personaje1.vida}, Vida de {nombre2}: {personaje2.vida}")
        turno += 1

    if personaje1.vida <= 0 and personaje2.vida <= 0:
        print("\nEmpate.")
    elif personaje1.vida <= 0:
        print(f"\n¡{nombre2} ha ganado!")
    else:
        print(f"\n¡{nombre1} ha ganado!")


if __name__ == "__main__":
    main()