tasks = []
#Função de adiconar as tarefas
def adicionar_tarefas():
    tarefa = input("Digite a tarefa: ")
    tasks.append(tarefa)
    print("Tarefa adicionada!")
    return
#Função de mostrar tarefas
def mostrar_tarefas():
    if len(tasks) == 0:
        print("Nenhuma tarefa cadastrada!")
    else:
        print("\n==== Suas tarefas ====")
        for i, tarefa in enumerate(tasks, 1):
            print(f"{i}, {tarefa}")
    return
#excluir tarefa da lista
def excluir_tarefas():
    if len(tasks) == 0:
        ("Nenhuma tarefa para excluir.")
        return
    for i, tarefa in enumerate(tasks, 1):
        print(f"{i}. {tarefa}")
    escolha = int(input("Qual tarefa deseja excuir? "))
    tasks.pop(escolha - 1)
    print("Tarefa Excluída!")
while True:    
    print("==== Bem Vindo ao Gerenciador de tarefas!")
    opcao= input("1. Adicionar Tarefa \n2. Mostrar Tarefas \n3. Excluir Tarefas \n4. Sair.\n ")
    if opcao == "1":
        adicionar_tarefas()
    if opcao == "2":
        mostrar_tarefas()
    if opcao == "3":
        excluir_tarefas()
    if opcao == "4":
        break
 
