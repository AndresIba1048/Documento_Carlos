class Pila:
    def __init__(self):
        self.elementos = []

    def push(self, elemento):
        self.elementos.append(elemento)
        print(f"{elemento} agregado a la pila.")

    def pop(self):
        if not self.esta_vacia():
            elemento = self.elementos.pop()
            print(f"{elemento} eliminado de la pila.")
            return elemento
        else:
            print("La pila está vacía, no se puede eliminar ningún elemento.")
            return None

    def esta_vacia(self):
        return len(self.elementos) == 0


pila = Pila()
pila.push(10)
pila.push(20)
pila.push(30)

pila.pop()  
pila.pop()  
pila.pop()  
pila.pop() 
