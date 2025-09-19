from sys import path


path.append('modulos')

import usuario
import contrasena

def solicitar_credenciales():
    intentos = 3
    while intentos > 0:
        try:
            user = input("Por favor, ingresa tu nombre de usuario: ")
            passwd = input("Por favor, ingresa tu contraseña: ")
            
            if usuario.verificar_usuario(user) and contrasena.verificar_contrasena(passwd):
                print("Bienvenido, administrador.")
                return
            else:
                intentos -= 1
                print(f"Credenciales incorrectas. Te quedan {intentos} intentos.")
        
        except Exception as e:
            print(f"Ha ocurrido un error: {e}")
    
    print("Has agotado todos los intentos. No tienes privilegios de administrador.")


solicitar_credenciales()
