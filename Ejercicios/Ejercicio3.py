def calcular_imc(peso, estatura):
    if estatura <= 0 or peso <= 0:
        return None # Indicate invalid input
    else:
        imc = peso / (estatura ** 2)
        return round(imc, 2)

def clasificar_imc(imc):
    if imc is None:
        print("No se puede clasificar el IMC debido a valores inválidos de peso o estatura.")
    elif imc < 18.5:
        print(f"Clasificación: Bajo peso (IMC: {imc})")
    elif 18.5 <= imc < 25:
        print(f"Clasificación: Normal (IMC: {imc})")
    elif 25 <= imc < 30:
        print(f"Clasificación: Sobrepeso (IMC: {imc})")
    else:
        print(f"Clasificación: Obesidad (IMC: {imc})")

peso_usuario = float(input("Introduce tu peso en kg: "))
estatura_usuario = float(input("Introduce tu estatura en metros: "))

resultado_imc = calcular_imc(peso_usuario, estatura_usuario)
if resultado_imc is not None:
    print(f"Tu índice de masa corporal es {resultado_imc}")
    clasificar_imc(resultado_imc)
else:
    print("El peso y la estatura deben ser valores positivos para calcular el IMC.")