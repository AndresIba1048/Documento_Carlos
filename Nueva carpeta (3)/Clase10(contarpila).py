class Pila:
    def __init__(self):
        self.elementos = []

    def push(self, elemento):
        self.elementos.append(elemento)

    def pop(self):
        if not self.esta_vacia():
            return self.elementos.pop()
        else:
            print("La pila está vacía.")
            return None

    def esta_vacia(self):
        return len(self.elementos) == 0

    def __str__(self):
        return str(self.elementos)

class PilaContadora(Pila):
    def __init__(self):
        super().__init__()
        self.contador_push = 0
        self.contador_pop = 0

    def contar_agregados(self):
        return self.contador_push

    def contar_eliminados(self):
        return self.contador_pop

    
    def push(self, elemento):
        super().push(elemento)
        self.contador_push += 1

    
    def pop(self):
        elemento = super().pop()
        if elemento is not None:
            self.contador_pop += 1
        return elemento


pila = PilaContadora()


pila.push(1)
pila.push(2)
pila.push(3)
pila.push(4)
pila.push(5)
pila.push(6)

print("Pila :", pila)

pila.pop()
pila.pop()


print("Elementos agregados:", pila.contar_agregados())  
print("Elementos eliminados:", pila.contar_eliminados()) 


print("Estado actual de la pila:", pila)  
