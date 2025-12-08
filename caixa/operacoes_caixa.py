from ..db.db import SessionLocal
from ..db.models import Produto, Compra, Item
from datetime import datetime
from .utils_caixa import buscar_produto

session = SessionLocal()


# inicia uma nova compra
def iniciar_compra(id_cliente):
    nova = Compra(
        id_cliente=id_cliente,
        data=datetime.now()
    )

    session.add(nova)
    session.commit()
    session.refresh(nova)

    print(f"\ncompra iniciada! id da compra: {nova.id_compra}")
    return nova.id_compra


# adiciona um item na compra
def adicionar_item(id_compra, id_produto, quantidade):
    produto = buscar_produto(id_produto)

    if not produto:
        print("produto não encontrado!")
        return False

    if quantidade > produto.quantidade:
        print("estoque insuficiente!")
        return False

    subtotal = quantidade * produto.preco

    novo_item = Item(
        id_compra=id_compra,
        id_produto=id_produto,
        quantidade=quantidade,
        subtotal=subtotal
    )

    session.add(novo_item)
    produto.quantidade -= quantidade
    session.commit()

    print(f"item adicionado: {produto.nome} | qtd: {quantidade} | subtotal: R${subtotal:.2f}")
    return True
