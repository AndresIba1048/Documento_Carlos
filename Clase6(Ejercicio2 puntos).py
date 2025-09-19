def obtener_puntos_asignaturas():
    asignaturas = ["Matemáticas", "Física", "Química"]
    puntos = {}

    for asignatura in asignaturas:
        puntos[asignatura] = int(input(f"Ingrese los puntos de {asignatura}: "))

    return puntos

def mostrar_puntos_asignaturas(puntos):
    total_puntos = 0

    for asignatura, puntos_asig in puntos.items():
        print(f'{asignatura} tiene {puntos_asig} puntos.')
        total_puntos += puntos_asig

    print(f'\nEl número total de puntos del curso es: {total_puntos}')

puntos_asignaturas = obtener_puntos_asignaturas()
mostrar_puntos_asignaturas(puntos_asignaturas)
