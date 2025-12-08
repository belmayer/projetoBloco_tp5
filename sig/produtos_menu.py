# sig/produtos_menu.py
# menus e operações CRUD para produtos e fornecedores no SIG

from ..db.db import SessionLocal
from ..db.models import Produto, Fornecedor, ProdutoFornecedor
import pandas as pd
import os

def menu_produtos():
    # menu de produtos e fornecedores (crud e associações)
    while True:
        print("\n--- produtos / fornecedores (sig) ---")
        print("1 - listar produtos")
        print("2 - adicionar produto")
        print("3 - atualizar produto")
        print("4 - remover produto")
        print("5 - listar fornecedores")
        print("6 - adicionar fornecedor")
        print("7 - associar produto <-> fornecedor")
        print("8 - listar produtos por fornecedor")
        print("9 - voltar")
        opc = input("Escolha: ")

        if opc == "1":
            listar_produtos()
        elif opc == "2":
            adicionar_produto()
        elif opc == "3":
            atualizar_produto()
        elif opc == "4":
            remover_produto()
        elif opc == "5":
            listar_fornecedores()
        elif opc == "6":
            adicionar_fornecedor()
        elif opc == "7":
            associar_produto_fornecedor()
        elif opc == "8":
            listar_produtos_por_fornecedor()
        elif opc == "9":
            break
        else:
            print("opção inválida!")

# ---------- produtos ----------
def listar_produtos():
    # lista todos os produtos no banco
    session = SessionLocal()
    produtos = session.query(Produto).all()
    print("\nprodutos:")
    for p in produtos:
        print(f"{p.id_produto} - {p.nome} | estoque: {p.quantidade} | preço: R${p.preco:.2f}")
    session.close()

def adicionar_produto():
    # adiciona novo produto via input
    nome = input("nome do produto: ").strip()
    if not nome:
        print("nome inválido.")
        return
    try:
        quantidade = int(input("quantidade inicial: "))
        preco = float(input("preço: ").replace(",", "."))
    except Exception:
        print("quantidade e preço devem ser numéricos.")
        return

    session = SessionLocal()
    novo = Produto(nome=nome, quantidade=quantidade, preco=preco)
    session.add(novo)
    session.commit()
    print(f"produto '{nome}' adicionado com id {novo.id_produto}.")
    session.close()

def atualizar_produto():
    # atualiza nome/estoque/preço de um produto existente
    try:
        idp = int(input("id do produto: "))
    except Exception:
        print("id inválido.")
        return
    session = SessionLocal()
    p = session.query(Produto).filter_by(id_produto=idp).first()
    if not p:
        print("produto não encontrado.")
        session.close()
        return
    novo_nome = input(f"nome ({p.nome}): ").strip() or p.nome
    try:
        nova_qtd = input(f"quantidade ({p.quantidade}): ").strip()
        nova_qtd = int(nova_qtd) if nova_qtd != "" else p.quantidade
        novo_preco = input(f"preço ({p.preco:.2f}): ").strip()
        novo_preco = float(novo_preco.replace(",", ".")) if novo_preco != "" else p.preco
    except Exception:
        print("valores inválidos.")
        session.close()
        return
    p.nome = novo_nome
    p.quantidade = nova_qtd
    p.preco = novo_preco
    session.commit()
    print("produto atualizado.")
    session.close()

def remover_produto():
    # remove produto por id (cuidado: não remove itens históricas)
    try:
        idp = int(input("id do produto a remover: "))
    except Exception:
        print("id inválido.")
        return
    session = SessionLocal()
    p = session.query(Produto).filter_by(id_produto=idp).first()
    if not p:
        print("produto não encontrado.")
        session.close()
        return
    confirma = input(f"confirma remover '{p.nome}'? (s/n): ").lower()
    if confirma == "s":
        session.delete(p)
        session.commit()
        print("produto removido.")
    else:
        print("operação cancelada.")
    session.close()

# ---------- fornecedores ----------
def listar_fornecedores():
    # lista todos os fornecedores
    session = SessionLocal()
    fts = session.query(Fornecedor).all()
    print("\nfornecedores:")
    for f in fts:
        print(f"{f.id_fornecedor} - {f.nome}")
    session.close()

def adicionar_fornecedor():
    # adiciona novo fornecedor
    nome = input("nome do fornecedor: ").strip()
    if not nome:
        print("nome inválido.")
        return
    session = SessionLocal()
    novo = Fornecedor(nome=nome)
    session.add(novo)
    session.commit()
    print(f"fornecedor '{nome}' adicionado com id {novo.id_fornecedor}.")
    session.close()

def associar_produto_fornecedor():
    # cria vínculo entre produto e fornecedor
    try:
        idp = int(input("id do produto: "))
        idf = int(input("id do fornecedor: "))
    except Exception:
        print("ids inválidos.")
        return
    session = SessionLocal()
    # verifica existência
    p = session.query(Produto).filter_by(id_produto=idp).first()
    f = session.query(Fornecedor).filter_by(id_fornecedor=idf).first()
    if not p:
        print("produto não encontrado.")
        session.close()
        return
    if not f:
        print("fornecedor não encontrado.")
        session.close()
        return
    existente = session.query(ProdutoFornecedor).filter_by(id_produto=idp, id_fornecedor=idf).first()
    if existente:
        print("associação já existe.")
        session.close()
        return
    vinc = ProdutoFornecedor(id_produto=idp, id_fornecedor=idf)
    session.add(vinc)
    session.commit()
    print("associação criada.")
    session.close()

def listar_produtos_por_fornecedor():
    # lista produtos vinculados a um fornecedor
    try:
        idf = int(input("id do fornecedor: "))
    except Exception:
        print("id inválido.")
        return
    session = SessionLocal()
    query = """
        SELECT p.id_produto, p.nome, p.quantidade, p.preco
        FROM produto p
        JOIN produto_fornecedor pf ON pf.id_produto = p.id_produto
        WHERE pf.id_fornecedor = :idf
    """
    df = pd.read_sql_query(query, session.bind, params={"idf": idf})
    print(f"\nprodutos do fornecedor {idf}:")
    print(df if not df.empty else "nenhum registro")
    session.close()
