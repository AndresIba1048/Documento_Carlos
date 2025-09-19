from sys import path
path.append('modulos')

import usuario
import contrasena

def login():
    intentos = 3
    while intentos > 0:
        try:
            user = input("Por favor, ingresa tu nombre de usuario: ")
            passwd = input("Por favor, ingresa tu contraseña: ")
            
            if usuario.verificar_usuario(user) and contrasena.verificar_contrasena(user, passwd):
                print("Bienvenido, administrador.")
                return True
            else:
                intentos -= 1
                print(f"Credenciales incorrectas. Te quedan {intentos} intentos.")
        
        except Exception as e:
            print(f"Ha ocurrido un error: {e}")
    
    print("Has agotado todos los intentos. No tienes privilegios de administrador.")
    return False

def crear_usuario():
    user = input("Por favor, ingresa un nuevo nombre de usuario: ")
    passwd = input("Por favor, ingresa una nueva contraseña: ")
    
    if contrasena.verificar_contrasena(user, passwd):
        print("Error: La contraseña ya está en uso por otro usuario.")
    else:
        usuario.agregar_usuario(user)
        contrasena.agregar_contrasena(user, passwd)  
        print(f"Usuario '{user}' creado exitosamente.")

def menu():
    while True:
        print("Bienvenido al sistema:")
        print("1) Login")
        print("2) Crear un nuevo usuario")
        print("0) Salir")
        
        opcion = input("Seleccione una opción (1, 2 o 0 para salir): ")
        
        if opcion == '1':
            if login():
              pass
        elif opcion == '2':
            crear_usuario()
        elif opcion == '0':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Por favor, seleccione 1, 2 o 0.")


menu()
