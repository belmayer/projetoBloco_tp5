from .utils_caixa import listar_produtos, buscar_cliente, cadastrar_cliente_automatico, cadastrar_cliente_manual
from .operacoes_caixa import iniciar_compra, adicionar_item
from .nota_fiscal import fechar_compra


def menu_caixa():
    while True:
        print("=== MENU DO CAIXA ===")
        print("1 - Registrar nova compra")
        print("2 - Listar produtos")
        print("3 - Voltar ao menu principal")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            # loop para garantir entrada numérica válida
            while True:
                entrada = input("Informe o ID do cliente: ")

                if not entrada.isdigit():
                    print("o ID deve ser um número.")
                    continue

                id_cliente = int(entrada)
                cliente = buscar_cliente(id_cliente)

                if cliente:
                    break

                print("cliente não encontrado.")
                print("1 - cadastrar automaticamente")
                print("2 - cadastrar manualmente")
                print("3 - cancelar")

                escolha = input("Escolha: ")

                if escolha == "1":
                    cliente = cadastrar_cliente_automatico()
                    id_cliente = cliente.id_cliente
                    break

                elif escolha == "2":
                    nome = input("informe o nome do cliente: ")
                    cliente = cadastrar_cliente_manual(nome)
                    id_cliente = cliente.id_cliente
                    break

                elif escolha == "3":
                    continue

                else:
                    print("opção inválida.")



                   

            id_compra = iniciar_compra(id_cliente)
            # inicia uma nova compra no sistema 

            while True:
                id_prod = int(input("ID do produto (0 para finalizar): "))
                if id_prod == 0: # interrompe o laço e encerra a etapa
                    break

                qtd = int(input("Quantidade: "))
                adicionar_item(id_compra, id_prod, qtd)
                # chama a função que registra o item no banco
                # essa função cria um item ligado a compra atual,
                # desconta o estoque e calcula subtotal 

            fechar_compra(id_compra)

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            print("retornando ao menu principal...")
            break

        else:
            print("opção inválida!")
