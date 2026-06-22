frutas = [" maça", "banana", "uva"]
print(frutas)

#ver primeiro elemento da lista 
print(frutas[0])
 
#retornando demais elementos no seu index 
print(frutas[1])
print(frutas[2])

#modificando
frutas[1] = "laranja"
print(frutas)

#adicionando 
frutas.append("pera")
print(frutas)

#adicinar no começo da lista 
frutas.insert(0, "Abacaxi")
print(frutas)

# removendo da lista
frutas.remove("uva")
print(frutas)

#tamanho da lista 
numero = [1, 2, 4, 3]
print(len(numero))

#ordenar
numero.sort()
print(numero)

#inverter
numero.reverse()
print(numero)

#verificar se existe 
print(2 in numero)

#adicionando varios elementos 
numero = [10, 20, 30] + numero
print(numero)

#percorrer com for
for n in numero:
    print(n)

    