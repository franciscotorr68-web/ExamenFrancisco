import math

def comparar_numeros(num1, num2):
    if num1 == num2:
        return 'Los dos números son iguales'
    elif num1 > num2:
        return f'Mayor: {num1}; Menor: {num2}'
    else:
        return f'Mayor: {num2}; Menor: {num1}'

numero1 = float(input("Escriba el primer número: "))
numero2 = float(input("Escriba el segundo número: "))

resultado = comparar_numeros(numero1, numero2)
print(resultado)
