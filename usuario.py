usuarios = ["admin"]

def verificar_usuario(usuario):
    return usuario.lower() in usuarios

def agregar_usuario(usuario_nuevo):
    global usuarios
    usuarios.append(usuario_nuevo.lower())
