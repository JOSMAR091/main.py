def ejercicio1():
    num = int(input("Ingrese un número entero: "))
    if num < 0:
        print(f"El número {num} es negativo.")
    else:
        print(f"El número {num} no es negativo.")

def ejercicio2():
    num = int(input("Ingrese un número entero: "))
    print(f"El número {num} tiene {len(str(abs(num)))} dígitos.")

def ejercicio3():
    num = int(input("Ingrese un número entero: "))
    es_primo = True
    if num < 2:
        es_primo = False
    else:
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                es_primo = False
                break
    if es_primo:
        print(f"El número {num} es primo.")
    else:
        print(f"El número {num} no es primo.")

def ejercicio4():
    lista = []
    for i in range(4):
        lista.append(int(input(f"Ingrese el número {i+1}: ")))
    mayor = max(lista)
    posicion = lista.index(mayor)
    print(f"La lista es: {lista}")
    print(f"El mayor número es {mayor} y está en la posición {posicion} (índice).")

def ejercicio5():
    numeros = [1,1,2,3,3,2,5,6,2,7,8,4,3,1]
    sin_duplicados = list(set(numeros))
    print(f"Lista original: {numeros}")
    print(f"Lista sin duplicados: {sin_duplicados}")

# Menú principal
while True:
    print("\n===== MENÚ DE EJERCICIOS =====")
    print("1. Determinar si un número es negativo")
    print("2. Contar cuántos dígitos tiene un número")
    print("3. Determinar si un número es primo")
    print("4. Encontrar el mayor de 4 números y su posición en la lista")
    print("5. Eliminar duplicados de una lista")
    print("6. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        ejercicio1()
    elif opcion == "2":
        ejercicio2()
    elif opcion == "3":
        ejercicio3()
    elif opcion == "4":
        ejercicio4()
    elif opcion == "5":
        ejercicio5()
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")
