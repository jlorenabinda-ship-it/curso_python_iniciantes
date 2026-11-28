peso=float(input("Digite o seu peso:"))
altura=float(input("Digite a sua altura:"))

imc=peso/(altura**2)

classe=""

if imc>0 and imc<18.5:
    classe="abaixo do peso"
elif imc>=18.5 and imc<25:
    classe="peso normal"
elif imc>=25 and imc<30:
    classe="sobrepeso"
elif imc>=30 and imc<35:
    classe="obesidade grau 1"
elif imc>=35 and imc<40:
    classe="obesidade grau 2"
elif imc>=40:
    classe="obesidade grau 3"
else:
    classe="error"


if classe !="error":
    print (f"O seu IMC é {imc:.2f} e você está em {classe}.") 
else:
    print("IMC incorreto.")      



      
      
      

