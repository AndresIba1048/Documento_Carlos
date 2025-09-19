mensaje=input("mensaje: ")

mensaje_cifrado = ""
mensaje_cifrado2 = ""
for char in mensaje:
    print(char)
salto=1
for char in mensaje:
    valor_original = ord(char)
    valor_cifrado = valor_original + salto
    char_cifrado = chr(valor_cifrado)
    mensaje_cifrado += char_cifrado

print("cifrado:", mensaje_cifrado)

salto=2
for char in mensaje:
    valor_original2 = ord(char)
    valor_cifrado2 = valor_original2 + salto
    char_cifrado2 = chr(valor_cifrado2)
    mensaje_cifrado2 += char_cifrado2

print("cifrado:", mensaje_cifrado2)
