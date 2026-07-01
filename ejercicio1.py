
def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Actualizar estados
5. Mostrar estudiantes
6. Salir
=====================================""")
    
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción (1-6): "))
            if 1<= opcion <= 6:
                return opcion
            print("Error: debe ser una de las opciones que se muestran en el menu (1-6)")
        except ValueError:
            print("Error: debe ser un valor númerico del 1 al 6")

def mostrar_estudiantes(lista):
    if not lista:
        print("Error: no se ha registrado ningun alumno")
        return
    print("*"*30)
    for estudiante in lista:
        print("NOMBRE:", estudiante["estudiante"])
        print("EDAD:", estudiante["edad"])
        print("NOTA:", estudiante["nota"])
        print("ESTADO:", estudiante["estado"])
        print("*"*30)



estudiante = []

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        pass
    elif opcion == 2:
        pass
    elif opcion == 3:
        pass
    elif opcion == 4:
        pass
    elif opcion == 5:
        mostrar_estudiantes(estudiante)
    else:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break
