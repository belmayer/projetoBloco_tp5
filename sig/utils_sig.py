from ..db.db import SessionLocal
from ..db.models import Fornecedor, Produto, ProdutoFornecedor

def fornecedor_existe(id_fornecedor: int) -> bool:
    # verifica se fornecedor existe
    session = SessionLocal()
    f = session.query(Fornecedor).filter_by(id_fornecedor=id_fornecedor).first()
    session.close()
    return f is not None

def produto_existe(id_produto: int) -> bool:
    # verifica se produto existe
    session = SessionLocal()
    p = session.query(Produto).filter_by(id_produto=id_produto).first()
    session.close()
    return p is not None

def get_fornecedor(id_fornecedor: int):
    # retorna objeto fornecedor ou None
    session = SessionLocal()
    f = session.query(Fornecedor).filter_by(id_fornecedor=id_fornecedor).first()
    session.close()
    return f
