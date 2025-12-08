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


# função que verifica se existe cliente
def validar_cliente(id_cliente):
    cliente = session.query(Cliente).filter_by(id_cliente=id_cliente).first()
    return cliente is not None


# função que busca produto pelo id
def buscar_produto(id_produto):
    produto = session.query(Produto).filter_by(id_produto=id_produto).first()
    return produto
