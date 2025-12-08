from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .db import Base


# ---------------------------------------------------------
# TABELA CLIENTE
# ---------------------------------------------------------
class Cliente(Base):
    __tablename__ = "cliente"

    id_cliente = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)

    compras = relationship("Compra", back_populates="cliente")


# ---------------------------------------------------------
# TABELA COMPRA
# ---------------------------------------------------------
class Compra(Base):
    __tablename__ = "compra"

    id_compra = Column(Integer, primary_key=True)
    id_cliente = Column(Integer, ForeignKey("cliente.id_cliente"))
    data = Column(DateTime)  

    cliente = relationship("Cliente", back_populates="compras")
    itens = relationship("Item", back_populates="compra")


# ---------------------------------------------------------
# TABELA PRODUTO
# ---------------------------------------------------------
class Produto(Base):
    __tablename__ = "produto"

    id_produto = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)

    itens = relationship("Item", back_populates="produto")
    fornecedores = relationship("ProdutoFornecedor", back_populates="produto")


# ---------------------------------------------------------
# TABELA FORNECEDOR
# ---------------------------------------------------------
class Fornecedor(Base):
    __tablename__ = "fornecedor"

    id_fornecedor = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)

    produtos = relationship("ProdutoFornecedor", back_populates="fornecedor")


# ---------------------------------------------------------
# TABELA PRODUTO_FORNECEDOR (N:N)
# ---------------------------------------------------------
class ProdutoFornecedor(Base):
    __tablename__ = "produto_fornecedor"

    id_produto = Column(Integer, ForeignKey("produto.id_produto"), primary_key=True)
    id_fornecedor = Column(Integer, ForeignKey("fornecedor.id_fornecedor"), primary_key=True)

    produto = relationship("Produto", back_populates="fornecedores")
    fornecedor = relationship("Fornecedor", back_populates="produtos")


# ---------------------------------------------------------
# TABELA ITEM (ITENS DA COMPRA)
# ---------------------------------------------------------
class Item(Base):
    __tablename__ = "item"

    id_item = Column(Integer, primary_key=True)
    quantidade = Column(Integer, nullable=False)
    subtotal = Column(Float, nullable=False)  
    id_compra = Column(Integer, ForeignKey("compra.id_compra"), nullable=False)
    id_produto = Column(Integer, ForeignKey("produto.id_produto"), nullable=False)

    compra = relationship("Compra", back_populates="itens")
    produto = relationship("Produto", back_populates="itens")
