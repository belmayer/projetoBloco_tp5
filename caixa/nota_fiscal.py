from ..db.db import SessionLocal
from ..db.models import Item, Produto, Compra, Cliente

session = SessionLocal()

def fechar_compra(id_compra):
    compra = session.query(Compra).filter_by(id_compra=id_compra).first()

    if not compra:
        print("compra não encontrada.")
        return

    cliente = session.query(Cliente).filter_by(id_cliente=compra.id_cliente).first()
    itens = session.query(Item).filter_by(id_compra=id_compra).all()

    if not itens:
        print("nenhum item foi adicionado.")
        return

    total = sum(i.subtotal for i in itens)

    print("\n========== NOTA FISCAL ==========")
    print(f"Data: {compra.data.strftime('%d/%m/%Y %H:%M:%S')}")

    if cliente:
        print(f"Cliente: {cliente.nome}")
    else:
        print("Cliente: não identificado")

    print("\nItem  Quant.  Preço    Total")
    print("--------------------------------")

    for idx, item in enumerate(itens, start=1):
        produto = session.query(Produto).filter_by(id_produto=item.id_produto).first()

        print(
            f"{idx:<5} {item.quantidade:<7} "
            f"{produto.preco:<8.2f} {item.subtotal:.2f}"
        )
        print(f"      Produto: {produto.nome}\n")

    print(f"Itens: {len(itens)}")
    print(f"Total: {round(total, 2)}")
    print("==================================\n")
