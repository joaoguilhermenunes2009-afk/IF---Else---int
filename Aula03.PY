# n1 = int(input("digite o primeiro um numero: "))
# n2 = int(input("digite o segundo numero: "))
# print(f"A soma e: " ,n1 + n2)
# preco = float(input("Digite o valor de compra: "))
# pago = float(input("Digite o valor pago:"))
# troco = pago - preco
# print(f"O troco será de R$" ,troco)

# n1 = int(input("digite o 1 numero: "))
# n2 = int(input(" Digite o 2 numero: "))
# soma = n1 + n2
# subtracao = n1 - n2
# multiplicacao = n1 * n2
# if n1 != 0:
#     divisao = n1/n2
# else:
#     divisao = "não e possivel pois e 0 "
# if n2 != 0:
#     divisao = n1/n2
# else:
#     divisao = "não e possivel pois e 0 "
# print(f"soma:{soma}")
# print(f"subtração: {subtracao}")
# print(f"Multiplicação: {multiplicacao}")
# print(f"Divisão: {divisao}")


# n1 = int(input("Insira seu ano de nacimento: "))
# n2 = int(input("insitra sua data de mote ou o ano atual: "))
# subtracao = n2 - n1
# print(f"Idade atual: {subtracao}")
# if subtracao >= 18:
#     idade = " vc e maior de idade!"
# else:
#     idade = "vc e menor de idade!!!!"
# print(f" {idade} ")

# n1 = int(input("digite a senha do servidor: "))
# if n1 == 1234:
#     senha = "Acesso Permitido. "
# else:
#     senha = "Senha negada tente novamente mais tarde. "
# print(f"{senha}")

# n1 = int(input("insira um numero: "))
# if n1 % 2 == 0:
#     print("O numero e par> ")
# else: 
#     print("O numero e inpar>")

nota = flout(input("Digite a nota do aluno( 0 a 10):"))
if 0 <= nota <=10:
    if nota >= 7:
        print("aprovado!")
    else:
        print("Reprovado! :(")
else:
    print("Nota invalida! Por favor, dirijase a secretaria pois ha um erro.")
print