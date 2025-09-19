def obtener_nivel_y_dinero(puntuacion):
    niveles = {
        0.0: "inaceptable",
        0.4: "aceptable",
        0.6: "meritorio"
    }
    
    dinero_base = 2400
    
    if puntuacion in niveles:
        nivel = niveles[puntuacion]
    elif puntuacion > 0.6:
        nivel = "meritorio"
    else:
        nivel = None
    
    if nivel:
        dinero = dinero_base * puntuacion
    else:
        dinero = 0
    
    return nivel, dinero

def leer_puntuacion():
    try:
        entrada = input("Introduce la puntuación del empleado (número): ").strip()
        if not entrada:
            raise ValueError("Entrada vacía. Por favor, introduce una puntuación.")
        
        puntuacion = float(entrada)
        
        if puntuacion not in [0.0, 0.4] and puntuacion < 0.6:
            raise ValueError("Puntuación no válida.")
        
        return puntuacion
    except ValueError as e:
        print(e)
        return None

def main():
    puntuacion = None
    while puntuacion is None:
        puntuacion = leer_puntuacion()
    
    nivel, dinero = obtener_nivel_y_dinero(puntuacion)
    
    if nivel:
        print(f"El nivel de puntuación es '{nivel}' y el empleado recibirá ${dinero:.2f}.")
    else:
        print("La puntuación introducida no es válida.")


main()
