while True:

        play = input("Bem vindo à o banco master, para começar digite 'sim'.")
        if play == 'sim':
                valor = float(input("Qual o valor da casa?"))
                salario = float(input("Quanto você recebe por mês?"))
                tempo = int(input("Em quantos anos você pretende pagar?"))
                calc1 = salario * 0.3
                calc2 = 12 * tempo
                calc3 = valor / calc2
                if calc1 < calc3:
                    print("Emprestimo excede 30% do salario, Emprestimo Negado.")
                    break
                else: 
                    print("Emprestimo aprovado.")
                break
        else:
                print("Certo, tenha um bom dia.")  
                break