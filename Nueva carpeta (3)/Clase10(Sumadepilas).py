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

def sumar_pilas(pila1, pila2):
    nueva_pila = Pila()
   
    for elemento in pila1.elementos:
        nueva_pila.push(elemento)
    for elemento in pila2.elementos:
        nueva_pila.push(elemento)
    return nueva_pila


pila1 = Pila()
pila2 = Pila()


pila1.push(1)
pila1.push(2)
pila1.push(3)

pila2.push(4)
pila2.push(5)
pila2.push(6)


suma_de_pilas = sumar_pilas(pila1, pila2)


print("Pila 1:", pila1)
print("Pila 2:", pila2)
print("Suma de Pilas:", suma_de_pilas)


