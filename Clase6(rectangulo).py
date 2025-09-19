def dibujar_rectangulo():
    anchura = int(input("Introduce la anchura del rectángulo: "))
    altura = int(input("Introduce la altura del rectángulo: "))
    
    for i in range(altura):
        print('0' * anchura)

dibujar_rectangulo()
