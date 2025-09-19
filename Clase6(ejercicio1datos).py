def obtener_datos_usuario():
    nombre = input("Ingrese su nombre: ")
    edad = input("Ingrese su edad: ")
    direccion = input("Ingrese su dirección: ")
    telefono = input("Ingrese su teléfono: ")

    return {
        "nombre": nombre,
        "edad": edad,
        "direccion": direccion,
        "telefono": telefono
    }

def mostrar_datos_usuario(datos):
    mensaje = f'{datos["nombre"]} tiene {datos["edad"]} años, vive en la dirección "{datos["direccion"]}" con el teléfono "{datos["telefono"]}".'
    print(mensaje)

datos_usuario = obtener_datos_usuario()

mostrar_datos_usuario(datos_usuario)
