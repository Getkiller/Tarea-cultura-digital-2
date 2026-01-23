import math

def mostrar_menu():
    print("\n--- Calculadora Pro ---")
    print("1. Suma (+)")
    print("2. Resta (-)")
    print("3. Multiplicación (*)")
    print("4. División (/)")
    print("5. Potencia (^)")
    print("6. Raíz Cuadrada (√)")
    print("7. Logaritmo")
    print("8. Salir")

def calcular():
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-8): ")

        if opcion == '8':
            print("¡Hasta luego!")
            break

        if opcion in ['1', '2', '3', '4', '5']:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))

            if opcion == '1':
                print(f"Resultado: {num1 + num2}")
            elif opcion == '2':
                print(f"Resultado: {num1 - num2}")
            elif opcion == '3':
                print(f"Resultado: {num1 * num2}")
            elif opcion == '4':
                if num2 != 0:
                    print(f"Resultado: {num1 / num2}")
                else:
                    print("Error: No se puede dividir por cero.")
            elif opcion == '5':
                print(f"Resultado: {num1 ** num2}")

        elif opcion == '6':
            num = float(input("Ingresa el número: "))
            if num >= 0:
                print(f"Resultado: {math.sqrt(num)}")
            else:
                print("Error: No se puede calcular la raíz de un número negativo.")

        elif opcion == '7':
            num = float(input("Ingresa el número: "))
            if num > 0:
                base = input("Ingresa la base (deja vacío para log natural): ")
                if base == "":
                    print(f"Resultado: {math.log(num)}")
                else:
                    base = float(base)
                    if base > 0 and base != 1:
                        print(f"Resultado: {math.log(num, base)}")
                    else:
                        print("Error: Base inválida.")
            else:
                print("Error: El número debe ser mayor que cero.")

        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    calcular()

