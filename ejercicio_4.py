"""Ejercicio 4  — “Escape Room: La Bóveda” """

energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = "" 
forzar = 0
agente = input("Ingrese el nombre de su agente: ")

while not agente.isalpha():
    print("Nombre ingresado invalido. El nombre debe contener solo letras!")
    agente = input("Ingrese el nombre de su agente: ")

while energia>0 and tiempo>0 and cerraduras_abiertas<3 and not (alarma and tiempo<=3):
    print(f"Energía: {energia}. Tiempo: {tiempo}. Cerraduras: {cerraduras_abiertas}. Alarma: {alarma}.")
    print("""   1.Forzar Cerradura
                2.Hackear Panel.
                3.Descansar""")
    opcion=input("Seleccione la opcion que desee realizar (1,2 o 3)")

    while not opcion.isdigit() or int(opcion)<1 or int(opcion)>3:
        print("La opcion ingresada no es correcta, recuerde que debe escribir 1, 2 o 3 dependiendo de la opcion que desee realizar.")
        opcion = input("Intente nuevamente. Seleccione la opcion que desee realizar.")

    if opcion == "1":

        forzar += 1
        energia -=20
        tiempo -=2

        if forzar == 3:
            alarma = True
            print("La cereradura se trabo y se activa la alarma !!")

        else:
            if energia<40:
                riesgo = input("Riesgo de alarma. Ingrese un numero un numero enter 1 y 3: ")
                while not riesgo.isdigit or int(riesgo)<1 or int(riesgo)>3:
                    print("Usted ha ingresado un valor incorrecto. Debe ingresar un numero entero: 1, 2 o 3: ")
                    riesgo = input("Riesgo de alarma. Ingrese un numero entre 1 y 3: ")

                if riesgo == 3:
                    alarma = True
                    print("Se ha activado la alarma!!")

            if not alarma:
                cerraduras_abiertas += 1
                print ("Se ha abierto una cerradura.")

    elif opcion == "2":

        forzar = 0
        energia -= 10
        tiempo -= 3

        for i in range(4):
            codigo_parcial += "A"
            print(f"Intentando Hackeo {i+1}/4")

        if len(codigo_parcial) >= 8:
            cerraduras_abiertas +=1
            print("Se ha hackeado una cerradura !!")

    elif opcion == "3":

        forzar = 0
        energia +=15
        if energia > 100:
            energia = 100

        tiempo -=1

        if alarma:
            energia -=10
            print("-10 de energía mientras descansas debido a la alarma.")

if cerraduras_abiertas == 3:

    print("Has abierto las 3 cerraduras ¡Victoria!")

elif alarma and tiempo <=3:

    print("Sistema bloqueado por la alarma... Es una derrota.")

elif energia <=0 or tiempo <=0:

    print("Te has quedado sin tiempo o energia... Es una derrota.")

