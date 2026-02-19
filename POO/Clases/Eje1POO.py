import math

class Ejercicio1():
    def __init__(self):
        self.numero1 = float(input("Escriba el primer número: "))
        self.numero2 = float(input("Escriba el segundo número: "))


    def comparar_numeros(self):
        if self.num1 == self.num2:
            return 'Los dos números son iguales'
        elif self.num1 > self.num2:
            return f'Mayor: {self.num1}; Menor: {self.num2}'
        else:
            return f'Mayor: {self.num2}; Menor: {self.num1}'
        