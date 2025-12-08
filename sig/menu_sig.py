# sig/menu_sig.py
# menu principal do sig (sistema de informação gerencial)
# define a função menu_sig() que será importada por main.py

# importa menus específicos do sig
from .clientes_menu import menu_clientes
from .produtos_menu import menu_produtos
from .menu_consultas import menu_consultas
from .carga_excel import main as carga_excel_main

def menu_sig():
    # menu principal do sig — laço principal
    while True:
        print("\n=== MENU SIG ===")
        print("1 - Clientes")
        print("2 - Produtos / Fornecedores")
        print("3 - Consultas e Relatórios")
        print("4 - Carga Excel (fornecedores)")
        print("5 - Voltar")
        escolha = input("Escolha: ")

        if escolha == "1":
            menu_clientes()
        elif escolha == "2":
            menu_produtos()
        elif escolha == "3":
            menu_consultas()
        elif escolha == "4":
            # executa rotina de carga do excel
            carga_excel_main()
        elif escolha == "5":
            print("retornando ao menu principal...")
            break
        else:
            print("opção inválida!")

if __name__ == "__main__":
    menu_sig()
