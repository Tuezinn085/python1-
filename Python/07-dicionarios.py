pessoa = {
    "nome": "Michel",
    "idade": 20
}

print(pessoa)

print(pessoa["nome"])

#alterando valores 
pessoa["idade"] = 21
print(pessoa)

#adicionando novo dado
pessoa["cidade"] = "São Paulo"

#removendo
del pessoa["idade"]
print(pessoa)

pessoaNova = {
    "primeironome": "Vânia",
    "idade":50
}

#ver chaves
print(pessoaNova.keys())

#ver valores
print(pessoaNova.values())

#ver chave e valor
print(pessoaNova.items())

#verificar se a chave existe 
print("nome" in pessoaNova)
print("primeironome" in pessoaNova)

#usar get 
print(pessoaNova.get("primeironome"))

#percorrer
for chave, valor in pessoaNova.items():
    print(chave, ":", valor)

