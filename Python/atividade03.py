import math 

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

resto = num1 % num2

cima = math.ceil(num1)

baixo = math.floor(num2)

print(f"O resto da divisão é: {resto}")
print(f"O primeiro número arredondado para cima: {cima}")
print(f"O segundo número arredondado para baixo: {baixo}")



#dicionário vazio
usuario = {}


nome = input("Digite seu nome completo: ")
salario = float(input("Digite seu salário: "))
profissao = input("Digite sua profissão: ")

#informações
usuario["nome"] = nome
usuario["salário"] = salario
usuario["profissão"] = profissao

#Exibir chaves e valores
print("\n Dados do Dicionário ")
for chave, valor in usuario.items():
    print(f"{chave}: {valor}")

#Verificar se existe
if "salário" in usuario:
    print("\nA chave 'salário' existe no dicionário!")

#Exibir os valores
print("Apenas os valores guardados:", usuario.values())


#Range numeros
for numero in range(10, 0, -1):
    
    if numero == 7:
        continue
        
    if numero == 3:
        break
        
    print(numero)


    
#lista
def somar_elementos(lista):
    acumulador = 0  
    
    for numero in lista:
        acumulador = acumulador + numero  
        
    return acumulador  

minha_lista = [5, 10, 15, 20]
resultado = somar_elementos(minha_lista)

print(f"A soma dos números da lista é: {resultado}")



#Senha
senha_correta = "1234"

#loop infinito
while True:
    
    tentativa = input("Digite a senha de acesso: ")
    
    
    if tentativa == senha_correta:
        print("Acesso liberado! Bem-vindo.")
        break
    
    else:
        print("Senha incorreta! Tente novamente.")



#calcular a raiz
        import math

def calcular_raiz(valor):
    try:
       
        numero = float(valor)
        
        if numero < 0:
            return "Erro: Não é possível calcular a raiz quadrada de um número negativo."
            
    
        raiz = math.sqrt(numero)
        return f"A raiz quadrada de {numero} é {raiz:.2f}"
        
    except ValueError:
       
        return "Erro: Você não digitou um número válido."

entrada = input("Digite um número para saber a sua raiz quadrada: ")

resultado_final = calcular_raiz(entrada)
print(resultado_final)

