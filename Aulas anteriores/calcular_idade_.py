ano_atual = 2026

nome=input("digite o seu nome:")
ano_nascimento=int(input(f"Olá,{nome},digite o ano que você nasceu:"))
#print(type(ano_nascimento))
idade=ano_atual-ano_nascimento

maior_idade=True if idade >=18 else False
can_vote=True if idade>=16 else False   
can_drive=True if maior_idade else False

print("maior de idade" if idade >=18 else "menor de idade")

print(f"Olá, {nome}, você tem {idade} anos de vida!!")
print(f"Você{""if can_drive else "não"} pode dirigir.")

