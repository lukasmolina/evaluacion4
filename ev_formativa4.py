def menu():
    print("=== MENÚ PRINCIPAL ===")
    print("1.Asientos disponibles")
    print("2.Reservar asientos")
    print("3.Liberar asientos")
    print("4.Historial de reservas")
    print("5.Salir")

def opcion1(opcion, asientos_totales):
    if opcion==1:
        print("La cantidad de asientos totales es de: ", asientos_totales)
    return

def opcion2(opcion, asientos_totales):
    if opcion==2:
        asiento_reservado= int(input("Ingrese el numero de asientos que desee reservar "))
        if asiento_reservado>0 and asiento_reservado <= asientos_totales:
            asientos_totales = asientos_totales- asiento_reservado
            historial+= 1
            print("Asientos disponibles:", asientos_totales)
        else:
            print("No se encuentrasn asientos disponibles")
    return asientos_totales

def opcion3(opcion, asientos_totales):
    if opcion==3:
        asiento_liberado= int(input("Ingrese cuantos asientos desee liberar"))
        if asiento_liberado>0 and asiento_liberado<=100:
            asientos_totales= asiento_liberado+asientos_totales
            historial-= 1
            print("Se han liberado ", asiento_liberado,"asientos")
        else:
            print("Ingrese un numero valido")
    return asientos_totales            

def opcion4(opcion, historial):
    if opcion==4:
        print("La cantidad de reservas hechas durante la sesion es",historial)

def opcion5(opcion):
    if opcion==5:
        print("Fin del programa")
        return True


historial=5
asientos_totales=100
while True:
    menu()
    try:
        opcion= int(input("Ingrese una opcion "))
    except:
        print("Ingrese una opcion valida")

    opcion1(opcion, asientos_totales)
    asientos_totales,historial=opcion2(opcion, asientos_totales,historial)
    asientos_totales,historial=opcion3(opcion, asientos_totales,historial)
    opcion4(opcion, historial)
    if opcion5(opcion):
        break
