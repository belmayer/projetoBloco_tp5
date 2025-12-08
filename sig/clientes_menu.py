from ..db.db import SessionLocal
from ..db.models import Cliente, Compra, Item
import pandas as pd


def menu_clientes():
    # cria o menu de opções para o usuário
    while True:
        print("\n--- clientes (sig) ---")
        print("1 - listar clientes com compras")
        print("2 - listar clientes sem compras")
        print("3 - clientes que mais gastaram")
        print("4 - voltar")
        
        opc = input("Escolha: ")

        # chama a função correspondente
        if opc == "1":
            clientes_compras()
        elif opc == "2":
            clientes_sem_compras()
        elif opc == "3":
            clientes_mais_gastaram()
        elif opc == "4":
            break
        else:
            print("opção inválida!")


def clientes_compras():
    # abre sessão no banco
    session = SessionLocal()

    # consulta clientes que têm compras
    query = """
        SELECT cl.id_cliente, cl.nome, 
               COUNT(c.id_compra) AS n_compras, 
               COALESCE(SUM(i.subtotal),0) AS total_gasto
        FROM cliente cl
        JOIN compra c ON c.id_cliente = cl.id_cliente
        LEFT JOIN item i ON i.id_compra = c.id_compra
        GROUP BY cl.id_cliente, cl.nome
        ORDER BY n_compras DESC
    """

    # executa query no pandas
    df = pd.read_sql_query(query, session.bind)

    print("\nclientes com compras:")
    print(df if not df.empty else "nenhum registro")

    # fecha sessão
    session.close()


def clientes_sem_compras():
    # abre sessão
    session = SessionLocal()

    # busca clientes sem compras
    query = """
        SELECT cl.id_cliente, cl.nome
        FROM cliente cl
        LEFT JOIN compra c ON c.id_cliente = cl.id_cliente
        WHERE c.id_compra IS NULL
        ORDER BY cl.nome
    """

    df = pd.read_sql_query(query, session.bind)

    print("\nclientes sem compras:")
    print(df if not df.empty else "nenhum registro")

    session.close()


def clientes_mais_gastaram(top: int = 10):
    # abre sessão
    session = SessionLocal()

    # consulta os clientes que mais gastaram
    query = f"""
        SELECT cl.id_cliente, cl.nome, 
               COALESCE(SUM(i.subtotal),0) AS total_gasto
        FROM cliente cl
        JOIN compra c ON c.id_cliente = cl.id_cliente
        JOIN item i ON i.id_compra = c.id_compra
        GROUP BY cl.id_cliente, cl.nome
        ORDER BY total_gasto DESC
        LIMIT {int(top)}
    """

    df = pd.read_sql_query(query, session.bind)

    print(f"\nclientes que mais gastaram (top {top}):")
    print(df if not df.empty else "nenhum registro")

    session.close()
