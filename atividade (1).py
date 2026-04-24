# Lista para armazenar as notas
notas = []

while True:
    # Exibição do Menu
    print("\n--- SISTEMA DE NOTAS ---")
    print("1 – Cadastrar nota")
    print("2 – Listar notas cadastradas")
    print("3 – Calcular média da turma")
    print("4 – Mostrar alunos aprovados e reprovados")
    print("5 – Encerrar programa")
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        # 1. Cadastrar Nota
        try:
            nota = float(input("Digite a nota do aluno (0 a 10): "))
            if 0 <= nota <= 10:
                notas.append(nota)
                print("Nota cadastrada com sucesso!")
            else:
                print("Erro: A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Erro: Por favor, digite um número válido.")

    elif opcao == '2':
        # 2. Listar Notas
        if not notas:
            print("Nenhuma nota cadastrada ainda.")
        else:
            print("\nNotas cadastradas:")
            for n in notas:
                print(f"- {n}")

    elif opcao == '3':
        # 3. Calcular Média
        if not notas:
            print("Não há notas para calcular a média.")
        else:
            soma = 0
            for n in notas:
                soma += n
            media = soma / len(notas)
            print(f"\nA média da turma é: {media:.2f}")

    elif opcao == '4':
        # 4. Mostrar Aprovados e Reprovados
        if not notas:
            print("Lista vazia.")
        else:
            print("\nSituação dos Alunos:")
            for n in notas:
                situacao = "APROVADO" if n >= 7 else "REPROVADO"
                print(f"Nota: {n} -> {situacao}")

    elif opcao == '5':
        # 5. Encerrar
        print("Encerrando o sistema. Até logo!")
        break

    else:
        print("Opção inválida! Tente novamente.")
