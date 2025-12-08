from ..db.db import SessionLocal
from ..db.models import Item, Produto

session = SessionLocal()
# cria uma sessão ativa do banco para executar consultas e comandos

def fechar_compra(id_compra):# define a função que finaliza uma compra específica
    itens = session.query(Item).filter_by(id_compra=id_compra).all()
    # busca todos os itens que pertencem a essa compra
    # usa o id da compra como filtro na tabela item
    # .all() retorna uma lista com todos os itens encontrados

    if not itens:
        print("nenhum item foi adicionado.")
        return

    total = sum(i.subtotal for i in itens)# calcula o total da compra somando o subtotal de cada item

    print("\n========== NOTA FISCAL ==========")

    for item in itens:
        produto = session.query(Produto).filter_by(id_produto=item.id_produto).first()
        # busca no banco o produto correspondente ao item atual
        print(f"{produto.nome} | qtd: {item.quantidade} | subtotal: R${item.subtotal:.2f}")

    print("\nTOTAL: R$ {:.2f}".format(total))
    print("==================================\n")
