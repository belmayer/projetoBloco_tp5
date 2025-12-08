from sqlalchemy import func
from ..db.db import SessionLocal
from ..db.models import Cliente, Compra, Produto, Item, Fornecedor, ProdutoFornecedor

#  função lista todos os clientes com:
# - quantidade de compras
# - total gasto
#  usa left join para incluir clientes que compraram pouco ou nada
def clientes_com_totais():
    session = SessionLocal()

    # monta consulta agregada com joins e somatórios
    resultados = (
        session.query(
            Cliente.id_cliente,
            Cliente.nome,
            func.count(Compra.id_compra).label("num_compras"),
            func.coalesce(func.sum(Item.subtotal), 0).label("total_gasto")
        )
        .outerjoin(Compra, Cliente.id_cliente == Compra.id_cliente)   # inclui clientes sem compras
        .outerjoin(Item, Compra.id_compra == Item.id_compra)         # soma os itens comprados
        .group_by(Cliente.id_cliente)
        .order_by(func.sum(Item.subtotal).desc())                    # ordena do que gastou mais para o que gastou menos
        .all()
    )

    session.close()

    print("\n--- CLIENTES COM TOTAL GASTO ---")
    for r in resultados:
        print(f"{r.id_cliente} - {r.nome} | compras: {r.num_compras} | total gasto: R$ {r.total_gasto:.2f}")


# esta consulta lista apenas clientes que nunca fizeram nenhuma compra
# usa left join e filtro por registros nulos
def clientes_sem_compras():
    session = SessionLocal()

    resultados = (
        session.query(Cliente)
        .outerjoin(Compra, Cliente.id_cliente == Compra.id_cliente)
        .filter(Compra.id_compra == None)  # clientes sem compras
        .all()
    )

    session.close()

    print("\n--- CLIENTES QUE NUNCA COMPRARAM ---")
    for c in resultados:
        print(f"{c.id_cliente} - {c.nome}")


# consulta produtos ordenados pelos mais vendidos
# soma a quantidade de itens vendidos por produto
def produtos_mais_vendidos():
    session = SessionLocal()

    resultados = (
        session.query(
            Produto.nome,
            func.sum(Item.quantidade).label("total_vendido")
        )
        .join(Item, Produto.id_produto == Item.id_produto)
        .group_by(Produto.id_produto)
        .order_by(func.sum(Item.quantidade).desc())  # mais vendidos primeiro
        .all()
    )

    session.close()

    print("\n--- PRODUTOS MAIS VENDIDOS ---")
    for p in resultados:
        print(f"{p.nome} | total vendido: {p.total_vendido}")


# consulta produtos que nunca foram vendidos
def produtos_nunca_vendidos():
    session = SessionLocal()

    resultados = (
        session.query(Produto)
        .outerjoin(Item, Produto.id_produto == Item.id_produto)
        .filter(Item.id_item == None)
        .all()
    )

    session.close()

    print("\n--- PRODUTOS NUNCA VENDIDOS ---")
    for p in resultados:
        print(f"{p.id_produto} - {p.nome}")


# consulta produtos com estoque abaixo de um limite (default = 5)
def estoque_critico(limite=5):
    session = SessionLocal()

    produtos = (
        session.query(Produto)
        .filter(Produto.quantidade < limite)
        .order_by(Produto.quantidade.asc())  # menor estoque primeiro
        .all()
    )

    session.close()

    print("\n--- ESTOQUE CRÍTICO (abaixo de", limite, ") ---")
    for p in produtos:
        print(f"{p.nome} | estoque: {p.quantidade}")


# lista todos os fornecedores e seus produtos associados (N:N)
def fornecedores_com_produtos():
    session = SessionLocal()

    fornecedores = session.query(Fornecedor).all()

    print("\n--- FORNECEDORES E SEUS PRODUTOS ---")
    for f in fornecedores:
        print(f"\n{f.id_fornecedor} - {f.nome}")

        # percorre tabela intermediária produto_fornecedor
        for assoc in f.produtos:
            print(f"   - {assoc.produto.nome}")

    session.close()


# lista todos os produtos fornecidos por um fornecedor específico
def produtos_por_fornecedor():
    session = SessionLocal()

    # usuário informa o ID
    id_fornecedor = input("informe o ID do fornecedor: ")

    fornecedor = session.query(Fornecedor).filter_by(id_fornecedor=id_fornecedor).first()

    if not fornecedor:
        print("fornecedor não encontrado.")
        session.close()
        return

    print(f"\n--- PRODUTOS DE {fornecedor.nome} ---")
    for assoc in fornecedor.produtos:
        print(f"- {assoc.produto.nome}")

    session.close()


# soma o valor total de todas as vendas registradas
def faturamento_total():
    session = SessionLocal()

    total = session.query(func.sum(Item.subtotal)).scalar() or 0

    session.close()

    print("\n--- FATURAMENTO TOTAL DO MERCADO ---")
    print(f"R$ {total:.2f}")


# agrupa por data da compra para mostrar o faturamento diário
def faturamento_por_dia():
    session = SessionLocal()

    resultados = (
        session.query(
            func.date(Compra.data),
            func.sum(Item.subtotal)
        )
        .join(Item, Compra.id_compra == Item.id_compra)
        .group_by(func.date(Compra.data))  # agrupa por dia
        .all()
    )

    session.close()

    print("\n--- FATURAMENTO POR DIA ---")
    for data, total in resultados:
        print(f"{data} | R$ {total:.2f}")


# mostra os 3 clientes que mais gastaram
def top3_clientes():
    session = SessionLocal()

    resultados = (
        session.query(
            Cliente.nome,
            func.sum(Item.subtotal).label("total_gasto")
        )
        .join(Compra, Cliente.id_cliente == Compra.id_cliente)
        .join(Item, Compra.id_compra == Item.id_compra)
        .group_by(Cliente.id_cliente)
        .order_by(func.sum(Item.subtotal).desc())
        .limit(3)
        .all()
    )

    session.close()

    print("\n--- TOP 3 CLIENTES QUE MAIS COMPRARAM ---")
    for nome, total in resultados:
        print(f"{nome}: R$ {total:.2f}")
