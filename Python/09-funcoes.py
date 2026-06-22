#funçoes 
def saudacao():
    print("olá, tudo bem?")

#acessando a funcao 
saudacao()

# função com parãmetro
def saudacao(nome):
    print("Olá,", nome)

#Acessando a funcao 
saudacao("Ana")

#fução de retorno 
def soma(a, b):
    return a + b

resultado = soma(5, 3)
print(resultado)

#exemplo com tratamento de erro 
try:
    numero = (input("Digite um número: "))
    print(numero)
except:
    print("Você digitou algo inválido!")

#try e except usando else e finally juntos
try:
    numero = int(input("Digite um número: ")) 
except ValueError:
    print("Erro: entrada inválida")
else:
    print("Você digitou:", numero)
finally:
    print("Programa finalizado")

#exemplo de função com try e except
def dividir(a, b):
    try:
        return a / b 
    except: ZeroDivisionError
    return "Error: divisão por zero"

print(dividir(10, 2))
print(dividir(23, 0))

#entrada do usuario
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
print(dividir(a, b))

import math 

#inteiro para cima 
print(math.celi)