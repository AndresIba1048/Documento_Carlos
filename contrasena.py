from collections import defaultdict

contrasenas = defaultdict(list)
contrasenas["admin"].append("hola_mundo")

def verificar_contrasena(usuario, contrasena):
    return contrasena in contrasenas[usuario]

def agregar_contrasena(usuario, contrasena_nueva):
    global contrasenas
    if not verificar_contrasena(usuario, contrasena_nueva):
        contrasenas[usuario].append(contrasena_nueva)
        print(f"Contraseña para '{usuario}' actualizada.")
    else:
        print(f"Error: La contraseña '{contrasena_nueva}' ya está en uso por otro usuario.")
