"""Ejercicio 2  — “Acceso al Campus y Menú Seguro” """

usuario_correcto = "alumno" 
clave_correcta = "python123" 
intentos= 0
logueo= False

while intentos<3 and not logueo:
    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")

    if usuario==usuario_correcto and clave==clave_correcta:
        logueo = True
    else:
        intentos += 1 
        print("El usuario o la clave ingresada no son correctos. ")

if not logueo:
    print("Cuenta bloqueda. ")
else:
    opcion = ""

    while opcion != "4":
        print("""\nMenú Campus:
                1. Ver estado de inscripción
                2. Cambiar clave. 
                3. Mostrar mensaje motivacional.
                4. Salir """)
        
        opcion = input("Ingrese la opcion que desee ejecutar: ")

        while not opcion.isdigit() or int(opcion)<1 or int(opcion)>4:
            print("La opcion ingresada es incorrecta. Debe elegir una opcion entre 1 y 4")
            opcion = input("Ingrese una opcion nuevamente: ")

        if opcion == "1":
            print("Usted está inscripto.")
        elif opcion == "2":
            clave_nueva = input("Ingrese una nueva clave de al menos 6 digitos: ")
            clave_confirmacion = input("Ingrese su clave nuevamente: ")

            if len(clave_nueva)<6:
                print("La clave es demasiado corta, debe tener al menos 6 caracteres")
            elif clave_nueva!=clave_confirmacion:
                print("Las claves no coinciden")
            else:
                clave_correcta=clave_nueva
                print("La clave ha sido cambiada de forma exitosa.")
        elif opcion == "3":
            print("Venis bien, no me bajes los brazos. Vos podes ! ")
        elif opcion == "4":
            print("Saliendo...")
