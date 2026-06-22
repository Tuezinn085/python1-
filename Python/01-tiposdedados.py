#comentário em uma linha

''' comentários:auxiliam
a deixar
"anotações" no codigo fonte" '''

# concatenação
print('Boas vindas a aulda de' + ' Python!')

#interpretação
print('Olá {} ' . format(input('Qual o seu nome? ')))

#tipo de dados em python - números (int, float, complex)
# Inteiro
idade = 20
print(idade)

# Decimal (float)
altura = 1.75
print(altura)

# Número complexo
numero_complexo = 2 + 3j
print(numero_complexo)

#texto(str)
nome = 'Michel Silva'
print(nome)

#booleano(bool)
ativo = True
print(ativo)

logado = False
print(logado)

#nenhum valor (NoneType)
valor = None
print(valor)

#Lista(list) mutável 
frutas = ["maçã", "banana", "uva"]
print(frutas)

#tupla(tuple) imutável
cores = ("vermelho", "azul", "verde")
print(cores)

#conjunto (set)
numeros = {1, 2, 3, 4}
print(numeros)

#Dicionário(dict) -> pares chave-valor
pessoa = {
    "nome": "Michel",
    "idade": 20
}
print(pessoa)



'''Python não tem constantes
 verdadeiras, mas usamos uma convenção
 para indicar que um valor não deve ser alterado.'''
PI = 3.14159
GRAVIDADE = 9.8

print('O valor de PI é', PI , '\nO valor de Gravidade é' , GRAVIDADE)
