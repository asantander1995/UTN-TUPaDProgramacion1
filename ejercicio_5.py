"""Ejercicio 5  — “Escape Room:"La Arena del 
Gladiador" """

gladiador = input("Ingrese el nombre de su Gladiador: ")
while not gladiador.isalpha() or gladiador == "":
    print("El nombre del gladiador ingresado no es valido o está vacío. Recuerde que solo debe contener letras.")
    gladiador = input("Ingrese el nombre de su gladiador: ")

#defino variables  
hp_gladiador = 100  
hp_enemigo = 100
pociones = 3
ataque_pesado = 15
rafaga_veloz = 5
danio_enemigo = 12
turno_gladiador = True

while hp_gladiador > 0 and hp_enemigo > 0:

    if turno_gladiador:

        print(f"Gladiador {gladiador}: {hp_gladiador} HP | Pociones: {pociones}")
        print(f"Enemigo: {hp_enemigo} HP")
        print("""\n

            1. Ataque pesado
            2. Rafaga Veloz
            3. Curarse""")
        
        opcion = input("Ingrese una opcion (1, 2 o 3) para continuar: ")

        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("La opcion ingresada no es correcta.")
            opcion = input("Ingrese una opcion (1, 2 o 3) para continuar: ")

        opcion = int(opcion)
        
        match opcion:

            case 1:

                if hp_enemigo < 20:
                    danio = ataque_pesado*1.5
                else:
                    danio = ataque_pesado

                hp_enemigo -= danio

                print(f"Has atacadao al enemigo por {danio} puntos de ataque")

                turno_gladiador = False


            case 2:
            
                for i in range (3):
                    hp_enemigo -= rafaga_veloz
                    print(f">golpe conectado por {rafaga_veloz} puntos de ataque")

                turno_gladiador = False


            case 3: 
            

                if pociones > 0:
                    hp_gladiador += 30
                    pociones -= 1
                    print(f"Te has curado. Ahora tienes {hp_gladiador} HP y te quedan {pociones} pociones.")
                elif pociones <=0:
                    print("No te quedan pociones... Pierdes el turno.")

                turno_gladiador = False

            case _: 

                print("La opcion ingresada no es correcta.")

    
    else:

        if hp_enemigo > 0:

            hp_gladiador -= danio_enemigo
            print(f"El enemigo te ataco por {danio_enemigo} puntos de daño.")

        turno_gladiador = True

""" • Si vida_jugador > 0: Mostrar "¡VICTORIA! [Nombre] ha ganado la batalla."  
• • Si vida_jugador <= 0: Mostrar "DERROTA. Has caído en combate."  """

if hp_gladiador > 0: 
    print(f"¡VICTORIA! {gladiador} ha ganado la batalla.")
elif hp_gladiador <= 0:
    print("DERROTA. Has caído en combate.")