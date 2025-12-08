# este menu centraliza todas as consultas e relatórios do SIG
# ele apenas chama as funções definidas em consultas.py

from .consultas import (
    clientes_com_totais,
    clientes_sem_compras,
    produtos_mais_vendidos,
    produtos_nunca_vendidos,
    estoque_critico,
    fornecedores_com_produtos,
    produtos_por_fornecedor,
    faturamento_total,
    faturamento_por_dia,
    top3_clientes
)

def menu_consultas():
    while True:
        print("\n=== CONSULTAS SIG ===")
        print("1 - Clientes com total gasto")
        print("2 - Clientes que nunca compraram")
        print("3 - Produtos mais vendidos")
        print("4 - Produtos nunca vendidos")
        print("5 - Estoque crítico")
        print("6 - Fornecedores e seus produtos")
        print("7 - Produtos por fornecedor")
        print("8 - Faturamento total")
        print("9 - Faturamento por dia")
        print("10 - Top 3 clientes")
        print("11 - Voltar")

        opc = input("Escolha: ")

        # cada opção chama uma consulta específica
        if opc == "1":
            clientes_com_totais()
        elif opc == "2":
            clientes_sem_compras()
        elif opc == "3":
            produtos_mais_vendidos()
        elif opc == "4":
            produtos_nunca_vendidos()
        elif opc == "5":
            estoque_critico()
        elif opc == "6":
            fornecedores_com_produtos()
        elif opc == "7":
            produtos_por_fornecedor()
        elif opc == "8":
            faturamento_total()
        elif opc == "9":
            faturamento_por_dia()
        elif opc == "10":
            top3_clientes()
        elif opc == "11":
            # encerra apenas o submenu, volta para menu SIG
            break
        else:
            print("opção inválida!")
