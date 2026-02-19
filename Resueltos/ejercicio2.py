def convertir_centimetros(cantidad_cm):
    if cantidad_cm <= 0:
        return 'Escriba una distancia mayor que cero.'
    else:
        km = cantidad_cm // 100000
        resto = cantidad_cm % 100000
        mts = resto // 100
        cms = resto % 100
        return f'{cantidad_cm} centímetros son {km} km {mts} m {cms} cm.'

print('CONVERTIDOR DE CM A KM, M Y CM')
cantidad_input = int(input('Escriba una distancia en centímetros: '))

resultado_conversion = convertir_centimetros(cantidad_input)
print(resultado_conversion)
