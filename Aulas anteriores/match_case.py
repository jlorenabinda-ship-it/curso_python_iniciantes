dia_semana = int(input("Digite o dia da semana:"))

match dia_semana:

    case 1:
        print("O dia da semana é domingo")
    case 2:
        print("O dia da semana é segunda-feira")
    case 3:
        print("O dia da semana é terça-feira")
    case 4:
        print("O dia da semana é quarta-feira")
    case 5:
        print("O dia da semana é quinta-feira")
    case 6:
        print("O dia da semana é sexta-feira")
    case 7:
        print("O dia da semana é sábado")
    case _:
        print("inválido")

