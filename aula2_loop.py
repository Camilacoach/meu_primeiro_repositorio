#for looping = lista de várias coisas que vc precisa achar (finita) -  vê todas as informações
#while = lista infinita - até achar par o looping
#range = cria o objeto do início ao final
#lista sempre começa do 0
lista= []
nome = "Camila"
idade = 18
email ="camila@ramorim.com"
lista = [nome,idade, email]
lista[-1]
#1. Crie uma lista frutas contendo as seguintes frutas: "maçã", "banana", "laranja", "uva"."
frutas =["maça", "banana", "laranja", "uva"]
 
 #2. Imprima o primeiro e o último elemento da lista.
frutas[0]
frutas[-1]

#3. Adicione a fruta "manga" ao final da lista
frutas =["maça", "banana", "laranja", "uva"]
frutas.append ("manga")
frutas = frutas + ["manga"]

#4.	Remova a fruta "banana" da 
frutas =["maça", "banana", "laranja", "uva"]
frutas.remove("banana")

#5. Substitua "laranja" por "abacaxi".
indice = frutas.index("laranja")
frutas[indice]= "abacaxi"

#6. Crie uma lista numeros contendo os números de 1 a 10.
numeros= list(range(1,11))

#7. Calcule e imprima a soma de todos os números da lista.
numeros= list(range(1,11))
soma = sum(numeros)
print(soma)

#8. Encontre e imprima o maior e o menor número da lista.
numeros = list(range(1,11))
maximo = max(numeros)
print(maximo)
minimo = min(numeros)
print(minimo)

#9.	Inverta a ordem dos elementos na lista e imprima a lista invertida.
numeros = list(range(1,11))
list(reversed(numeros))

#10. Crie uma lista cidades contendo as seguintes cidades: "São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba".
cidade = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]

#11. Ordene a lista cidades em ordem alfabética
cidade = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]
sorted(cidade)

#crescente = true
#decrescente = false

#12. Adicione a cidade "Porto Alegre" ao final da lista
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]
cidade = cidades + ["porto alegre"]

#ou
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]
cidades.append("Porto Alegre")
print(cidades)
#append = acrescentar algo na lista

#13. Encontre o índice da cidade "Curitiba" na lista
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]
indice = cidades.index("Curitiba")
print(indice)
#index = para achar o indice na lista

#14. Remova a cidade "Rio de Janeiro" da lista.
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba" ]
cidades.remove("Rio de Janeiro")
print(cidades)

#15. Crie duas listas lista1 e lista2, onde lista1 contém os números [1, 2, 3] e lista2 contém os números [4, 5, 6].
lista1= [1, 2, 3]
lista2= [4, 5, 6]
print(lista1)
print(lista2)

#16.Conecte lista1 e lista2 em uma nova lista lista3
lista1= [1, 2, 3]
lista2= [4, 5, 6]
lista3= lista1 + lista2
print(lista3)

#17.Imprima lista3.
print(lista3)

#18. Crie duas listas animais_domesticos e animais_selvagens, onde animais_domesticos contém ["cachorro", "gato", "coelho"] e animais_selvagens contém ["leão", "tigre", "urso"].
animais_domesticos= ["cachorro", "gato", "coelho"] 
animais_selvagens = ["leão", "tigre", "urso"]
print(animais_domesticos)
print(animais_selvagens)

#19. Conecte as duas listas em uma nova lista todos_animais.
animais_domesticos= ["cachorro", "gato", "coelho"] 
animais_selvagens = ["leão", "tigre", "urso"]
animais = animais_domesticos + animais_selvagens
print(animais)

#20. Imprima todos_animais.
print(animais)

#21.	Crie uma lista nomes contendo os nomes: "Ana", "Pedro", "Maria", "João".
nomes = ["Ana", "Pedro", "Maria", "João"]

#22.	Utilize um loop for para imprimir cada nome da lista.
nomes = ["Ana", "Pedro", "Maria", "João"]
for nome in nomes:
    print(nome)

#23. Crie uma nova lista nomes_maiusculos contendo os nomes da lista nomes em letras maiúsculas. Utilize um loop for para isso.
nomes = ["Ana", "Pedro", "Maria", "João"]
nomes_maiusculos = []
for nome in nomes:
    nome = nome.upper()
    nomes_maiusculos.append(nome)
    print(nome)

#Upper = deixar maiúsculo

#24.	Crie uma lista numeros contendo os números de 1 a 20. Utilize um loop for para imprimir 
numeros = list(range(1,21))
for numero in numeros:
    print(numero)

#list(range) = pra colocar todos os números em ordem
#25.	Usando a lista numeros, utilize um loop for para criar uma nova lista quadrados contendo o quadrado de cada número.
numeros= [10, 20 , 40, 160]
quadrado =[]
for numero in numeros:
    quadrado.append(numero**2)
    print(numero**2)

#26. Crie uma lista palavras contendo: "python", "java", "c", "javascript". Utilize um loop for para imprimir o tamanho (número de letras) de cada palavra.
#len é uma função embutida que retorna o número de itens em um objeto
lista1 =  [ "python", "java", "c", "javascript"]
for lista in lista1:
    len(lista1)
    print(len(lista1))

#27.	Crie uma lista idades contendo [12, 18, 25, 40, 60]. Utilize um loop for para imprimir "maior de idade" se a idade for >= 18 ou "menor de idade" se for < 18.
idades =[12, 18, 25, 40, 60]
for idade in idades:
    if idade >=18:
        print("maior de idade")
    else:
        print("menor de idade")

#28.	Crie uma lista notas contendo [5.5, 7.0, 8.3, 4.9, 6.2]. Utilize um loop for para contar quantos alunos estão aprovados (nota >= 7) e quantos estão reprovados (nota < 7).
notas= [5.5, 7.0, 8.3, 4.9, 6.2]
aprovados = 0
não_aprovados = 0
for bom in notas:
    if bom >= 7:
        print("aprovado")
    else:
        print("reprovado")

#29. Crie uma lista palavras com ["arara", "banana", "radar", "python"]. Utilize um loop for para identificar e imprimir quais palavras são palíndromos (iguais quando lidas de trás para frente).
lista1= ["arara", "banana", "radar", "python"]
for lista in lista1:
    if lista == lista[::-1]:
        print(f"{lista} é um palíndromo")

#30. Crie uma lista compras com ["arroz", "feijão", "batata", "carne"]. Utilize um loop for para imprimir cada item precedido da frase "Preciso comprar: ".
compras = ["arroz", "feijão", "batata", "carne"]
for produto in compras:
    print(f'preciso comprar {produto}')

#31. Escreva um programa que use um loop while para imprimir os números de 1 a 10.
#while serve p fazer uma looping infinito
#while sempre precisa de um break, assim ele continua assim p sempre
numero= 1
while numero <= 10:
    print(numero)
    numero = numero +1

#32. Usando um loop while, peça para o usuário digitar um número inteiro. O programa deve parar quando o usuário digitar o número 0.
while True:
    numero = int(input("digite um numero:"))
    print(numero)
    if numero==0:
          print("numero 0 digitado")
    break

#33. Utilize um loop while para calcular a soma dos números de 1 a 100
numero = 1
soma = 0
while numero <= 100:
    soma = soma + numero
    numero += 1
    print(soma)

#34. Peça para o usuário adivinhar um número secreto (por exemplo, 7). Use um loop while para continuar pedindo até que ele acerte.
while True:
    numero = int(input("digite um numero"))
    print(numero)
    if numero == 7:
        print("numero correto")
        break
    else:
        print("numero errado")

#35. Crie um loop while que imprima todos os números pares de 2 até 20.
numero = 2
while numero <= 20:
    print(numero)
numero = numero + 2