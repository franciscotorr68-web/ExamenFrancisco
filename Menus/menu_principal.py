
from Resueltos import Ejercicio1
from Resueltos import ejercicio2
from Ejercicios import Ejercicio3

from POO.Clases.Eje1POO import Ejercicio1

def menu_principal():
    while True:
        print("\nMenú Principal")
        print("Ejercicio1: Comparar Números")
        print("Ejercicio2: Convertir Centímetros")
        print("Ejercicio3: Calcular IMC")
        print("Fin")

        opcion = input("Seleccione una opción 1-3: ")
        
        match (opcion):
            case 1:
                #Ejercicio1()
                #crear el objeto de la clase
                e1 = Ejercicio1
                e1.comparar_numeros()
                print()
                print()
            case 2:
                ejercicio2()
                print()
            case 3: 
                Ejercicio3()
            case 4:
                print("Fin")

       
if __name__ == '__main__':
    menu_principal()
