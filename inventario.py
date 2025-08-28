# Lista onde vamos guardar os itens
inventario = []

# Mostra o menu
def mostrar_menu():
    print("\n==== MENU ====")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Listar inventário")
    print("4 - Sair")

# Função para adicionar item
def adicionar_item():
    nome = input("Digite o nome do item: ")
    quantidade = input("Digite a quantidade: ")

    # Cria um dicionário com o nome e a quantidade
    item = {
        "nome": nome,
        "quantidade": quantidade
    }

    # Adiciona na lista
    inventario.append(item)
    print("Item adicionado!")

# Função para remover item
def remover_item():
    nome = input("Digite o nome do item que deseja remover: ")
    encontrado = False

    for item in inventario:
        if item["nome"] == nome:
            inventario.remove(item)
            print("Item removido!")
            encontrado = True
            break

    if not encontrado:
        print("Item não encontrado.")

# Função para listar os itens
def listar_inventario():
    if len(inventario) == 0:
        print("O inventário está vazio.")
    else:
        print("\nItens no inventário:")
        for item in inventario:
            print("Nome:", item["nome"], "| Quantidade:", item["quantidade"])

# Programa principal com o laço while
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_item()
    elif opcao == "2":
        remover_item()
    elif opcao == "3":
        listar_inventario()
    elif opcao == "4":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Tente de novo.")

