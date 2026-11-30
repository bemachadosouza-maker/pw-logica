tarefas = []
feitas = []

while True:
    print("\n===== MINHAS TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        tarefa = input("Nova tarefa: ")
        tarefas.append(tarefa)
        feitas.append(False)
        print(f"'{tarefa}' adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa.")
        else:
            for i in range(len(tarefas)):
                status = "[X]" if feitas[i] else "[ ]"
                print(f"{i + 1}. {status} {tarefas[i]}")

            total = len(tarefas)
            concluidas = feitas.count(True)
            print(f"\n{concluidas}/{total} concluídas")

    elif opcao == "3":
        num = int(input("Número da tarefa: "))

        if num >= 1 and num <= len(tarefas):
            feitas[num - 1] = True
            print(f"'{tarefas[num - 1]}' concluída!")
        else:
            print("Número inválido!")

    elif opcao == "4":
        num = int(input("Número da tarefa: "))

        if num >= 1 and num <= len(tarefas):
            removida = tarefas.pop(num - 1)
            feitas.pop(num - 1)
            print(f"'{removida}' removida!")
        else:
            print("Número inválido!")

    elif opcao == "5":
        print("Tchau!")
        break

    else:
        print("Opção inválida!")