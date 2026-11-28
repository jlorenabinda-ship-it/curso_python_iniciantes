ano_atual = 2026

nome=input("digite o seu nome:")
ano_nascimento=int(input(f"olá,{nome},digite o ano que você nasceu:"))
#print(type(ano_nascimento))
idade=ano_atual-ano_nascimento

print(f"olá,{nome},você tem {idade} anos de vida!!")
#idade=17
if idade>=18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")

