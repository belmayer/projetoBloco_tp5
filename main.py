#  ponto de entrada principal do sistema
# ele apenas exibe o menu inicial e delega para Caixa ou SIG

from .caixa.menu_caixa import menu_caixa
from .sig.menu_sig import menu_sig


def main():
    # loop principal do sistema
    while True:
        print("\n=== SISTEMA MERCADO TP5 ===")
        print("1 - Caixa")
        print("2 - SIG")
        print("3 - Sair")

        opc = input("Escolha: ")

        # opção para acessar o módulo do caixa
        if opc == "1":
            menu_caixa()

        # opção para acessar o SIG (consultas, relatórios, cadastros etc.)
        elif opc == "2":
            menu_sig()

        # opção para encerrar o sistema
        elif opc == "3":
            print("Saindo...")
            break

        # qualquer entrada inválida cai aqui
        else:
            print("opção inválida!")


# executa o programa apenas quando chamado diretamente
# e não quando importado como módulo
if __name__ == "__main__":
    main()
