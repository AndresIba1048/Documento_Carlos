
numeroslista = [34, 67, 12, 89, 45, 23, 78, 56, 90, 11]
print("Lista de números aleatorios:", numeroslista)

numerosusuario = []
print("Ingresa 5 números:")
for _ in range(5):
    while True:
        try:
            num = int(input("Número: "))
            numerosusuario.append(num)
            break
        except ValueError:
            print("Por favor, ingresa un número válido.")

print("Lista de números ingresados por el usuario:", numerosusuario)

numerosiguales = set(numeroslista) & set(numerosusuario)
coincidencias = len(numerosiguales)

if coincidencias == 5:
    print("¡Ganaste la lotería!")
elif coincidencias >= 3:
    print("Muy cerca de la lotería, siga intentando.")
else:
    print("Siga participando.")
