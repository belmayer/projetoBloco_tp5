from ..db.db import SessionLocal
from ..db.models import Cliente, Produto

session = SessionLocal()


# função que lista produtos disponíveis
def listar_produtos():
    produtos = session.query(Produto).all()
    print("\n=== PRODUTOS DISPONÍVEIS ===")
    for p in produtos:
        print(f"{p.id_produto} - {p.nome} | estoque: {p.quantidade} | preço: R${p.preco:.2f}")
    print("============================\n")


# cadastra cliente automaticamente com nome padronizado
def cadastrar_cliente_automatico():
    novo = Cliente(nome="temporario")
    session.add(novo)
    session.commit()
    session.refresh(novo)

    # atualiza o nome após obter o id
    novo.nome = f"Cliente {novo.id_cliente}"
    session.commit()

    print(f"cliente cadastrado automaticamente: {novo.nome}")
    return novo


# cadastra cliente manualmente, mas ainda respeitando regra do tp5
def cadastrar_cliente_manual(nome_digitado):
    novo = Cliente(nome="temporario")
    session.add(novo)
    session.commit()
    session.refresh(novo)

    # regra do tp5: nome final deve ser Cliente #
    novo.nome = f"Cliente {novo.id_cliente}"
    session.commit()

    print(f"cliente cadastrado manualmente (nome padronizado): {novo.nome}")
    return novo


# busca cliente existente
def buscar_cliente(id_cliente):
    return session.query(Cliente).filter_by(id_cliente=id_cliente).first()



# função que busca produto pelo id
def buscar_produto(id_produto):
    produto = session.query(Produto).filter_by(id_produto=id_produto).first()
    return produto
