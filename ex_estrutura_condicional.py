#Questão 1
#par ou ímpar
num1 = 11
if num1 % 2 == 0:
    print ("o numero é par")
else:
    print("o numero é impar")

#Questão 2
#aprovado ou reprovado
# aprovado, se a nota for maior ou igual a 7
#reprovado, se a nota for menor que 7
ap1 = float(input("digite a nota da ap1"))
ap2 = float(input("digite a nota da ap2"))
ac = float(input("digite a nota da ac"))
media = 0.4 * ap1 + 0.4 *ap2 + 0.2 * ac
if media >= 7:
    print("aprovado")
else:
    print("reprovado")    

#Questão 3
#Cálculo de desconto
Valor = float(input("digite o valor da sua compra"))
if Valor > 100:
    preço_final = Valor - Valor * 0.1
    print(f"aplicar 10% de desconto aplicado a sua compra totalizando :{preço_final}")
else:
    preço_final = Valor
    print(f("valor final : {preço_final}"))

#Questão 4
#Conversão de Temperatura
Temperatura = float (input("digite a temperatura em celsius:"))
Converta_fahren = (Temperatura * 9 / 3) + 32
print (f"a temperatura convertida é {Converta_fahren}")

#Questão 5
#Maior Número (Dois Valores)
num1 = int(input("digite o número 1"))
num2 = int(input("digite o número 2"))
if num1 > num2:
    print ("o primeiro número é maior")
elif num2> num1:
    print ("o segundo é maior")
else:
    print ("os dois são iguais")

#Questão 6
#Maior Número (Três Valores)
n1 = int(input("digite o primeiro número"))
n2 = int(input("digite o segundo número"))
n3 = int(input("digite o terceiro número"))
if n1 > n2 and n3:
    print("o primeiro número é o maior")
elif n2> n1 and n3:
    print("o segundo número é o maior")
elif n3 > n1 and n2:
    print("o terceiro número é o maior")

#Questão 7
#Calculadora Simples
n1 = float(input("digite o primeiro número:"))
n2 = float(input("digite o segundo número:"))
operação = input("digite a operação")
if operação == "+":
    resultado = n1+n2
    print(f"resultado é {resultado}")
elif operação == "-":
    resultado = n1-n2
    print(f"resultado é {resultado}")
elif operação == "*":
    resultado = n1*n2
    print(f"resultado é {resultado}")
elif operação == "/":
    if n2!= 0:
        resultado= n1/n2
        print(f"resultado é {resultado}")
    else:
        print("divisão por zero")
else:
    print("operação inválida")

#Questão 8 - Contagem de Números
#questão excluída
lista = [ 3, -1, 0, 7, -5]
numero_positivo = 0
for n in lista:
    if n > 0:
        numero_positivo = numero_positivo + 1
        print("numero positivo")
    elif n < 0:
        numero_negativo= numero_negativo + 1
        print("numero negativo")
    else:
        print("numero é zero")
        print(f"numero_positivo: {numero_positivo}")
        print(f"numero_negativo: {numero_negativo}")

#Questão 9 - Ano bissexto
ano= 2024
if ano % 4 == 0:
    print("ano bissexto")
else:
    print("ano não bissexto")

#Questão 10 - Intervalo de Idade
idade1 = int(input("digite a idade"))
if idade1 >= 18 and idade1 <= 65:
    print("idade permitida")
else:
    print("idade não permitida")

#11. Acesso ao Sistema
usuário= input("digite o nome")
senha = input("digite a senha")
if usuário == "admin" and senha == "1234":
    print("acesso permitido")
else:
    print("acesso negado")

#12. Voto Obrigatório
idade= int(input("digite sua idade"))
if idade <= 16:
    print("não vota")
elif idade >= 18 and idade <= 70:
    print("voto obrigatório")
else:
    print("voto facultativo")

#13. Número Fora de Intervalo
numero_int= int(input("digite o número inteiro"))
if not (numero_int <= 10) and not (numero_int) >=50:
    print("dentro do intervalo")
else:
    print("fora do intervalo")

#14. Aluno Aprovado com Recuperação
media_final = float(input("digite sua média final"))
if media_final >= 7:
    print("aprovado")
elif media_final >= 5 and media_final <7:
    print("recuperação")
else:
    print("reprovado")
