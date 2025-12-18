# main.py

from librerias.operaciones import  sumar_lista, restar

if __name__ == "__main__":
    numeros = []

    print("Introduce números. Escribe 'fin' para terminar.")
    while True:
        entrada = input("Número: ")

        if entrada.lower() == "fin":
            break

        try:
            numero = float(entrada)
            numeros.append(numero)
        except ValueError:
            print("Valor no válido, intenta de nuevo.")

    if not numeros:
        print("No has introducido ningún número.")
    else:
        operacion = input("¿Quieres 'sumar' o 'restar'? ").lower()

        if operacion == "sumar":
            resultado = sumar_lista(numeros)
            print("Has introducido:", numeros)
            print("El resultado de la suma es:", resultado)

        elif operacion == "restar":
            if len(numeros) < 2:
                print("Necesitas al menos dos números para restar.")
            else:
                resultado = numeros[0]
                for n in numeros[1:]:
                    resultado = restar(resultado, n)

                print("Has introducido:", numeros)
                print("El resultado de la resta es:", resultado)
        else:
            print("Operación no reconocida. Escribe 'sumar' o 'restar'.")
