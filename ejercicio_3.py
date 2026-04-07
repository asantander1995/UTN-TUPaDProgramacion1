"""Ejercicio 3 (Alta) — “Agenda de Turnos con 
Nombres (sin listas)” """

operador = input("Ingrese nombre del operador: ")

while not operador.isalpha():
    print("El nombre del operador debe contener solo letras.")
    operador = input("Ingrese el nombre del operador: ")

lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""

opcion = ""

while opcion != "5":
    print("""\nMenú:
            1. Reservar turno.
            2. Cancelar turno.
            3. Ver agenda del día.
            4. Ver resumen general.
            5. Cerrar sistema""")
    
    opcion = input("Ingrese el numero de la opcion que desee realizar: ")

    while not opcion.isdigit() or int(opcion)<1 or int(opcion)>5:
        print("La opcion ingresada no es correcta.")
        opcion = input("Ingrese el numero de la opcion que desee realizar (1,2,3,4 o 5): ")

    if opcion == "1":  # reservar cita
        dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes: """)
        while dia !="1" and dia !="2":
            print("La opcion ingresada no es correcta.")
            dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes: """)
            
        nombre_paciente = input("Ingrese el nombre del paciente: ")
        while not nombre_paciente.isalpha():
            print("El nombre del paciente debe ser solo letras")
            nombre_paciente = input("Ingrese el nombre del paciente: ")

        if dia == "1":
            if nombre_paciente == lunes_1 or nombre_paciente == lunes_2 or nombre_paciente == lunes_3 or nombre_paciente == lunes_4:
                print("Ya exite turno.")
            else:
                if lunes_1 == "":
                    lunes_1 = nombre_paciente
                elif lunes_2 == "":
                    lunes_2 = nombre_paciente
                elif lunes_3 == "":
                    lunes_3 = nombre_paciente
                elif lunes_4 == "":
                    lunes_4 = nombre_paciente
                else:
                    print("Todos los turnos están ocupados.")

        else:
            if nombre_paciente == martes_1 or nombre_paciente == martes_2 or nombre_paciente == martes_3:
                print("Ya exite turno.")
            else:
                if martes_1 == "":
                    martes_1 = nombre_paciente
                elif martes_2 == "":
                    martes_2 = nombre_paciente
                elif martes_3 == "":
                    martes_3 = nombre_paciente
                else:
                    print("Todos los turnos están ocupados.")

    elif opcion == "2": #cancelar cita

        dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes""")
        while dia !="1" and dia !="2":
            print("La opcion ingresada no es correcta.")
            dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes""")
            
        nombre_paciente = input("Ingrese el nombre del paciente: ")
        while not nombre_paciente.isalpha():
            print("El nombre del paciente debe ser solo letras")
            nombre_paciente = input("Ingrese el nombre del paciente: ")

        if dia == "1":
            if nombre_paciente == lunes_1:
                lunes_1 = ""
            elif nombre_paciente == lunes_2:
                lunes_2 = ""
            elif nombre_paciente == lunes_3:
                lunes_3 = ""
            elif nombre_paciente == lunes_4:
                lunes_4 = ""
            else:
                print("Turno no encontrado.")
        else:
            if nombre_paciente == martes_1:
                martes_1 = ""
            elif nombre_paciente == martes_2:
                martes_2 = ""
            elif nombre_paciente == martes_3:
                martes_3 = ""

    elif opcion == "3": #ver agenda
        dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes""")
        while dia !="1" and dia !="2":
            print("La opcion ingresada no es correcta.")
            dia = input("""Ingrese la opcion que desea verificar:
                    1-Lunes
                    2-Martes""")
        if dia == "1":
            print(f"""Turno 1: {lunes_1 if lunes_1 !="" else "Libre"}
                    Turno 2: {lunes_2 if lunes_2 !="" else "Libre"}
                    Turno 3: {lunes_3 if lunes_3 !="" else "Libre"}
                    Turno 4: {lunes_4 if lunes_4 !="" else "Libre"}""")
            
        else:
            print(f"""Turno 1: {martes_1 if martes_1 !="" else "Libre"}
                    Turno 2: {martes_2 if martes_2 !="" else "Libre"}
                    Turno 3: {martes_3 if martes_3 !="" else "Libre"}""")
            
    elif opcion == "4": # resumen

        total_turnos_lunes = 4
        total_turnos_martes = 3
        turnos_ocupados_lunes = 0
        turnos_ocupados_martes = 0

        if lunes_1 != "":
            turnos_ocupados_lunes += 1
        if lunes_2 != "":
            turnos_ocupados_lunes += 1
        if lunes_3 != "":
            turnos_ocupados_lunes += 1
        if lunes_4 != "":
            turnos_ocupados_lunes += 1
        if martes_1 != "":
            turnos_ocupados_martes += 1
        if martes_2 != "":
            turnos_ocupados_martes += 1
        if martes_3 != "":
            turnos_ocupados_martes += 1

        print(f"""
                Lunes: {turnos_ocupados_lunes} turnos ocupados y {total_turnos_lunes-turnos_ocupados_lunes} turnos libres.
                Martes: {turnos_ocupados_martes} turnos ocupados y {total_turnos_martes-turnos_ocupados_martes} turnos libres
    """)
        
        if turnos_ocupados_lunes>turnos_ocupados_martes:
            print("Ustedf tiene mas turnos el día Lunes.")
        elif turnos_ocupados_martes>turnos_ocupados_lunes:
            print("Usted tiene mas turnos el día Martes")
        else:
            print("Tiene la misma cantidad de turnos ambos días.")

