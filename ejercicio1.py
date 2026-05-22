#Validaciones
#Creacion de menus (while) y validaciones
#acumuladores y contadores 
#uso de while para validar datos y ciclo for (ciclo finito de veces)
#Usar try y except dentro de las validaciones
#input(), int(), str()
#len(), upper (), isidig(), isalpha(), sum(), lower()

print("Atletas Gimnasio Municipal")
while True:
    try:
        cantAtletas=int(input("Ingrese cuántos Atletas desea registrar:\n"))
        if cantAtletas>0:
            break
        else:
            print("¡Registro de atleta inválido! Ingresa un entero positivo para continuar.")
    except ValueError:
        print("Ingrese un número")
elite=0
promesa=0
for i in range (cantAtletas):
    while True:
        codigo=input(f"Ingrese el código de Atleta {i+1}:\n")
        if len(codigo)>6 and " " not in codigo:
            break
        else:
            print("Debe tener más de 6 caracteres y sin espacios, vuelta a ingresarlo")
    while True:
        try:
            experiencia=int(input(f"Ingrese la experiencia en competencias oficiales del atleta {i+1}:\n")) #años de competición
            if experiencia>0:
                if experiencia>4:
                    elite+=1
                    break
                elif experiencia<=4:
                    promesa+=1
                    break
            else:
                print ("¡Error deportivo! Ingresa un número entero positivo para los años.")
        except ValueError:
            print("Ingrese un número")

print(f"¡El gimnasio cuenta con {elite} Atletas Élite y {promesa} Atletas Promesa! ¡Sistema listo para operar!")
    







