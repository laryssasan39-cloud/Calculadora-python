print('=== CALCULADORA ===')
print('1 - somar')
print('2 - subtrair')
print('3 - multiplicar')
print('4 - dividir')

opcao = input('escolha uma opção')
num1 = float(input('digite o primeiro número:'))
num2 = float(input('digite o segundo número:'))

if opcao =='1':
    resultado = num1 + num2
    print('resultado:',resultado)
elif opcao == '2':
    resultado = num1 - num2
    print('resultado:', resultado)
elif opcao == '3':
    resultado = num1 * num2
    print(' resultado:', resultado)
elif opcao == '4':
    resultado = num1 / num2
    print('resultado:',resultado)
else:
    print('opção inválida!')1
    