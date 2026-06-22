estudiantes = []

### Funciones ###

# Validaciones #

def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    else:
        return True

def validar_edad(edad):
    if edad <= 0:
        return False
    else:
        return True
    
def validar_nota(nota):
    if nota < 1.0 or nota > 7.0:
        return False
    else:
        return True

# Menu y opción #

def menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")

def opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion not in [1,2,3,4,5,6]:
                print("¡Debe seleccionar una opción entre 1 y 6!")
            else:
                return opcion
        except ValueError:
            print("¡Debe seleccionar un carácter numérico!")

### Opciones ###

# 1- Agregar Estudiante #

def agregar_estudiante(estudiantes):

    #Nombre#
    nombre = input("Ingrese el nombre del estudiante: ").title()

    if validar_nombre(nombre) == False:
        print("¡El nombre no puede estar vacío!")
        return
    
    #Edad#
    try:    
        edad = int(input("Ingrese la edad del estudiante: "))

        if validar_edad(edad) == False:
            print("¡La edad debe ser un número entero mayor que cero!")
            return
    except ValueError:
        print("¡Debe ingresar un carácter numérico!")
        return

    #Nota#
    try:
        nota = float(input("Ingrese la nota del estudiante: "))

        if validar_nota(nota) == False:
            print("¡La nota debe ser un número decimal entre 1.0 y 7.0!")
            return
    except ValueError:
        print("¡Debe ingresar un carácter numérico!")
        return

    #Crear diccionario y agregar a la lista#

    estudiante = {
        "Nombre" : nombre,
        "Edad" : edad,
        "Nota" : nota,
        "Aprobado" : False
    }

    estudiantes.append(estudiante)

    print("¡Estudiante agregado correctamente!")    

# 2- Buscar estudiante #

def buscar_estudiante(estudiantes, nombreBuscar):

    for i in range(len(estudiantes)):
        if estudiantes[i]["Nombre"] == nombreBuscar:
            return i
        else:
            return -1

# 4- Actualizar estados #

def actualizar_estados(estudiantes):

    for estudiante in estudiantes:
        if estudiante["Nota"] >= 4.0:
            estudiante["Aprobado"] = True
        else:
            estudiante["Aprobado"] = False

    

### Programa ###

while True:

    #Menú y Selección de Opción"
    menu()
    op = opcion()

    #Opción 1 Agregar Estudiante#
    if op == 1:
        agregar_estudiante(estudiantes)

    #Opción 2 Buscar Estudiante#

    elif op == 2:
        
        while True:
            nombreBuscar = input("Ingrese el nombre del estudiante que desea buscar: ").title()

            posicion = buscar_estudiante(estudiantes,nombreBuscar)

            if estudiantes[posicion]["Aprobado"] == True:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"


            if posicion != -1:
                print(f"\nEstudiante encontrado en la posición {posicion}")
                print(f"Nombre: {estudiantes[posicion]["Nombre"]}")
                print(f"Edad: {estudiantes[posicion]["Edad"]}")
                print(f"Nota: {estudiantes[posicion]["Nota"]}")
                print(f"Aprobado: {estado}")
                break
                    
    #Opción 3 Eliminar Estudiante#
    elif op == 3:
        while True:
            nombre = input("Ingrese el nombre del estudiante que desea buscar: ").title()

            if validar_nombre(nombre) == False:
                print("¡El nombre no puede estar vacío!")
                break

            else:
                posicion = buscar_estudiante(estudiantes,nombre)

                if posicion != -1:
                    del estudiantes[posicion]
                    break
                else:
                    print(f"El estudiante {nombre} no se encuentra registrado.")
                    break

    # Opción 4 Actualizar estados#

    elif op == 4:

        actualizar_estados(estudiantes)
        print("¡Los estados se actualizaron correctamente!")

    # Opción 5 Mostrar Estudiantes#

    elif op == 5:
        actualizar_estados(estudiantes)

        print("\n=== LISTA DE ESTUDIANTES ===")

        for estudiante in estudiantes:

            if estudiante["Aprobado"] == True:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            print(f"\nNombre: {estudiante["Nombre"]}")
            print(f"Edad: {estudiante["Edad"]}")
            print(f"Nota: {estudiante["Nota"]}")
            print(f"Aprobado: {estado}")
            print("*********************************************")


    
    #Opción 6#
    elif op == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break
