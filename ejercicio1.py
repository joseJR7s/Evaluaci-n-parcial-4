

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
        print("NOMBRE:", estudiante["nombre"])
        print("EDAD:", estudiante["edad"])
        print("NOTA:", estudiante["nota"])
        print("ESTADO:", estudiante["estado"])
        print("*"*30)

def agregar_estudiante(lista):
    while True:
        nombre = input("Ingrese su nombre: ")
        validacion,mensaje = validar_nombre(nombre)
        if validacion:
            break
        print(mensaje)
    while True:
        edad = input("Ingrese su edad: ")
        validacion,mensaje = validar_edad(edad)
        if validacion:
            break
        print(mensaje)
    while True:
        nota = input("Ingrese su nota: ")
        validacion,mensaje = validar_nota(nota)
        if validacion:
            break
        print(mensaje)
    estudiantes = {
        "nombre": nombre,
        "edad": int(edad),
        "nota": float(nota),
        "estado": False
    }
    lista.append(estudiantes)
    print("Alumno registrado éxitosamente")

def validar_nombre(valor):
    if not (valor.strip()):
        return False,"Error: el nombre no puede estar vacio"
    return True,""

def validar_edad(valor):
    try:
        edad = int(valor)
        if edad > 0:
            return True,""
        return False,"Error: la edad debe ser un valor mayor a 0"
    except ValueError:
        return False,"Error: la edad debe ser un valor númerico mayor a 0"

def validar_nota(valor):
    try:
        nota = float(valor)
        if 1.0 <= nota <= 7.0:
            return True,""
        return False,"Error: la nota debe ser un valor entre 1.0 a 7.0"
    except ValueError:
        return False,"Error: la nota debe ser un valor decimal entre 1.0 a 7.0"
    
def buscar_estudiante(valor,lista):
    for poscicion,alumno in enumerate(lista):
        if alumno["nombre"]==valor:
            return poscicion
    return -1

def eliminar_estudiante(valor,lista):
    posicion = buscar_estudiante(valor,lista)
    if posicion == -1:
        print(f"El estudiante {eliminar} no se encuentra registrado.")
        return
    else:
        lista.pop(posicion)
        print("Estudiante eliminado del sistema")


def actualizar_datos(lista):
    if not lista:
        print("Error: no hay estudiantes registrados")
        return
    for dato in lista:
        if dato["nota"]>=4.0:
            dato["estado"] == True
        else:
           dato["estado"] == False
    print("Datos actualizados correctamente")    
    

estudiante = []

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_estudiante(estudiante)
    elif opcion == 2:
        buscar_alumno = input("Ingrese el nombre del estudiante que desea buscar: ")
        posicion = buscar_estudiante(buscar_alumno,estudiante)
        if posicion == -1:
            print("Error: no se ha encontrado el alumno")
        else:
            print(f"Se ha encontrado éxitosamente el alumno y se encuentra en la posicion {posicion}")
    elif opcion == 3:
        eliminar = input("Ingrese el nombre del estudiante que desea eliminar: ")
        eliminar_estudiante(eliminar,estudiante)
    elif opcion == 4:
        actualizar_datos(estudiante)
    elif opcion == 5:
        mostrar_estudiantes(estudiante)
    else:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break
