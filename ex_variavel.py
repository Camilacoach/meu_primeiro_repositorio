# 1 - Crie variáveis que representam:
# sua idade 
idade_ = (18)
# sua altura
altura = (1.55)
# seu nome = "camila"
nome = ("Camila")
# se você é estudante
type (eh_estudante)
type (idade_)
type (altura)
eh_estudante = True



# 2 - O usuário digita a sua idade.
#     Converta essa entrada para número inteiro.
#     Some +5 anos e mostre o resultado.
idade = input ("Digite sua idade")
idade = int(idade) + 5
print(idade)

# 3 - Soma de números inteiros
numero_1 = int(3)
numero_2 = int(4)
print( numero_1 + numero_2)

# 3.1 - Ou assim
num1 = input("digite o primeiro numero:")
num2 = input( "digite o segundo numero:")
num1 = int (num1)
num2 = int(num2)
soma = num1 + num2
print (f"a soma é igual a : {soma}")

#Média de três números inteiros
n1=int (input("Digite o primeiro numero"))
n2= int (input("Digite o segundo numero"))
n3 = int ( input ("digite o terceio numero"))
media = ( n1 + n2 + n3)/3
print= (f"a media é igual a: {media}")

# media ponderada
ap1= float (input ("digite o primeiro numero:"))
ap2 = float (input("digite o segundo numero:"))
ac = float (input("digite o terceiro numero:"))
media = 0.4 * ap1 + 0.4 * ap2 + 0.2 * ac
print(media)

#manipulação de strings
Nome = input ("digite o nome completo")
nome.upper()
nome.split () [0]
len (nome)