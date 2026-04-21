import random

class MentalStack:
    def __init__(self):
        self.states = []

    ### agrega un estado mental al profe
    def push(self, state):
        self.states.append(state)

    ### Elimina el ultimo estado mental del profe
    def pop(self):
        if not self.is_empty():
            removed = self.states.pop()
            print(f"el profe Mideros ya no esta {removed} y dice: deja de molestar, cansón")
            return removed

    def top(self):
        if not self.is_empty():
            return self.states[-1]
        else:
            return None

    def is_empty(self):
        return len(self.states) == 0


class Mind:
    def __init__(self, person_name):
        self.person_name = person_name
        self.stack = MentalStack()
        self.emotions = [
            "Tranquilo",
            "Ansioso",
            "Enojado",
            "Feliz",
            "Confundido",
            "Motivado",
            "Depresivo",
            "Ingeniero",
            "lindo"
        ]

    ### el bot experimenta una nueva emoción aleatoria
    def feel_random(self):
        emotion = random.choice(self.emotions)
        self.stack.push(emotion)
        print(f"{self.person_name} ahora se siente {self.stack.top()}")

    ### elimina el ultimo estado mental
    def calm_down(self):
        removed = self.stack.pop()
        if not self.stack.is_empty():
            print(f"{self.person_name} regresa a estar {self.stack.top()}")
        else:
            print(f"{self.person_name} sigue con su clase")

    ### muestra el estado mental actual
    def current_state(self):
        state = self.stack.top()
        if state:
            print(f"El estado mental actual es {state}")


###simulacion

mind = Mind("profe Mideros")

while True:
    print("\n CLASE MARTES 4A ESTRUCTURA DE DATOS ")
    print("1. molestar al profe Mideros")
    print("2. Calmar")
    print("3. Ver estado actual")
    print("4. Salir")

    option = input("Selecciona una opción: ")

    if option == "1":
        mind.feel_random()
    elif option == "2":
        mind.calm_down()
    elif option == "3":
        mind.current_state()
    elif option == "4":
        print("Te fuiste de la clase")
        break
    else:
        print("Opción inválida.")
