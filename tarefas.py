lista = []
lista_remover = ""
sair = False

while sair == False:
    opcao = int(input("1. Adicionar tarefa\n2. Visualizar tarefas\n3. Remover tarefa\n4. Sair\nEscolha uma opção: "))

    if opcao == 1:
        tarefa = input("\nDigite a tarefa: ")
        lista.append(tarefa)
        print("Tarefa adicionada!\n")
    elif opcao == 2:
        if lista:
            print("\nTarefas:")
            for i, lista_enum in enumerate(lista, 1):
                print(f"{i}. {lista_enum}")
            print("\n")
        else:
            print("\nNenhuma tarefa cadastrada.\n")
    elif opcao == 3:
        if lista:
            for i, lista_enum in enumerate(lista, 1):
                lista_remover = lista_remover + f"\n{i}. {lista_enum}"
            lista_remover = lista_remover + "\n"
            opcao_remover = int(input(f"\nSelecione uma tarefa:\n{lista_remover}"))
            print("\n")

            if 0 <= opcao_remover <= len(lista):
                removida = lista.pop(opcao_remover - 1)
                for i, lista_enum in enumerate(lista, 1):
                    lista_remover = lista_remover + f"\n{i}. {lista_enum}"
                    lista_remover = lista_remover + "\n"
                print(f"Tarefa {removida} removida!\n")
            else:
                print("Índice inválido!\n")
        else:
            print("\nNenhuma tarefa cadastrada.\n")
    elif opcao == 4:
        print("Saindo do gerenciador de tarefas. Até mais!")
        sair = True
        break