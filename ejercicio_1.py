nombre = input("Ingrese nombre del/la cliente/a: ")

while not nombre.isalpha() or nombre == "":
    print("El nombre debe tener solo letras!")
    nombre = input("Ingrese el nombre nuevamente: ")

cantidad = input("Ingrese la cantidad de prodcutos que desea comprar: ")

while not cantidad.isdigit() or int(cantidad)<=0:
    print("Error! La cantidad de prodcutos debe ser un numero mayor que cero.")
    cantidad = input("Ingrese la cantidad de prodcutos nuevamente: ")

cantidad = int(cantidad)

total_con_descuento = 0
total_sin_descuento = 0

for i in range (1, cantidad+1):
    precio = input(f"Para producto {i} ingrese su precio: ")

    while not precio.isdigit():
        print("Error! El precio debe ser un numero entero.")
        precio = input(f"Para producto {i} ingrese su precio: ")

    precio = int(precio)

    total_sin_descuento += precio

    descuento = input("El producto tiene descuento? S/N: ").lower()

    while descuento != "s" and descuento != "n":
        print("Error! Ingrese S en caso de tener descuento o N en caso de no tenerlo.")
        descuento = input("El producto tiene descuento? S/N: ").lower()

    if descuento == "s":
        precio_con_descuento = precio*0.9
    else:
        precio_con_descuento = precio

    total_con_descuento += precio_con_descuento

ahorro_total = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"""\nCliente: {nombre}
\nTotal sin descuentos: ${total_sin_descuento}
\nTotal con descuentos: ${total_con_descuento}
\nAhorro total: ${ahorro_total}
\nPromedio por producto: ${promedio:.2f}


""")

