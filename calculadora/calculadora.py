print('---calculadora---')

numero1 = float(input('digite el primer numero: '))
numero2 = float(input('digite el numero segundo: '))

print('\nelija la operacion a realizar: ')
print('1. suma')
print('2. resta')
print('3. multiplicacion')
print('4. division')

operacion = int(input('ingrese el numero de la operacion: '))

if operacion == 1:
    resultado = numero1 + numero2
    print('el resultado de la suma es: ', resultado)
elif operacion == 2:
    resultado = numero1 - numero2
    print("el resultado de la resta es: ", resultado)
elif operacion == 3:
    resultado = numero1 * numero2
    print('el resultado de la multiplicacion es: ', resultado)
elif operacion == 4:
    if numero2 != 0:
        resultado = numero1 / numero2
        print('el resultado de la division es: ', resultado)
    else:
        print('error: division por cero no es posible')
print('gracias por usar la calculadora')
