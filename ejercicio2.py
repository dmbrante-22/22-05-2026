#bienvenida
print("¡Bienvenido al sistema de arriendos de Bicicletas EcoRuta!")
# Cantidad inicial de bicicletas
total_bicicletas = 50
bicicletas_disponibles = 50

# Contadores para informes
bicicletas_arrendadas = 0
bicicletas_devueltas = 0

opcion = 0

while opcion != 5:
    print('''
            ===MENÚ PRINCIPAL===
            1. Bicicletas disponibles
            2. Arrendar bicicleta
            3. Devolver bicicleta
            4. Historial de arriendos activos
            5. Salir
        ''')
    # Validamos que la opción sea numérica
    try:
        opcion = int(input("Ingrese una opción: "))
    except ValueError:
        print("Debe ingresar una opción numérica.")
    
    match opcion:
        case 1:
            print(f"Bicicletas disponibles: {bicicletas_disponibles}")
        case 2:
            if bicicletas_disponibles == 0:
                print("No quedan bicicletas disponibles.")
            else:
                while True:
                    try:
                        cantidad_arrendar = int(input("Ingrese la cantidad de bicicletas a arrendar: "))
                        if cantidad_arrendar <= 0:
                            print("La cantidad debe ser un número entero positivo.")
                        elif cantidad_arrendar > bicicletas_disponibles:
                            print("No hay suficientes bicicletas disponibles.")
                        else:
                            break
                    except ValueError:
                        print("Debe ingresar un número válido.")
                bicicletas_disponibles -= cantidad_arrendar
                bicicletas_arrendadas += cantidad_arrendar
                print("Arriendo realizado correctamente.")
        case 3:
            # Devolver bicicletas
            bicicletas_no_devueltas = bicicletas_arrendadas - bicicletas_devueltas
            if bicicletas_no_devueltas == 0:
                print("No hay bicicletas arrendadas para devolver.")
            else:
                while True:
                    try:
                        cantidad_devolver = int(input("Ingrese la cantidad de entradas a devolver: "))
                        if cantidad_devolver > bicicletas_no_devueltas:
                            print("No puede devolver más bicicletas de las que fueron arrendadas.")
                        else:
                            break
                    except ValueError:
                        print("Debe ingresar un número válido.")
                bicicletas_disponibles += cantidad_devolver
                bicicletas_devueltas += cantidad_devolver
                print("Devolución realizada correctamente.")
        case 4:
            # Mostrar informes
            print("\n--- INFORMES ---")
            print("Total de bicicletas:", total_bicicletas)
            print("Total de bicicletas disponibles:", bicicletas_disponibles)
            print("Total de bicicletas arrendadas:", bicicletas_arrendadas)
            print("Total de bicicletas devueltas:", bicicletas_devueltas)
        case 5:
            # Salir del programa
            print("Gracias por preferirnos")
        case _:
            # case _ funciona como el else
            print("Opción inválida. Intente nuevamente.")
