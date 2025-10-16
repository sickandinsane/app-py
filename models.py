# models do projeto

from datetime import datetime 
from sqlalchemy import (
    Column, Integer, String, ForeignKey, DateTime, Numeric, CheckConstraint

)
from sqlalchemy.orm import declarative_base, relationship
from sqlaclhemy import create_engine 
from sqlalchemy.orm import sessionmaker

# base para criar tabela do banco de dados
Base = declarative_base()


# ========== models ===========

class Cliente(Base): # model que representa o cliente 
    __tablename__ = "Clientes"

    id = Column(Integer, primary_key=True)
    nome = Column(String(120),  nullable=False)
    email = Column(String(120), nullable=False)
    telefone = Column(String(15), nullable=False)

# relacionamento: um cliente pode ter muitos pedidos
pedidos = relationship("Pedido", back_populates="cliente", cascade="all, delete-orphan")

def __repr__ (self):
    return f"<ClienteId={self.id}, nome ={self.nome}, email={self.email}>"

class Produto(Base): # model que representa o produto
    __tablename__ = "Produtos"

    id = Column(Integer, primary_key=True)
    nome_produto = Column(String(160), nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)
    estoque = Column(Integer, nullable=False, default=0)
    
    __table_args__ = (
        CheckConstraint('preco >= 0', name='ck_preco_produto'),
        CheckConstraint('estoque >= 0', name='ck_produto_estoque'),
    )
    
    #Relacionamentos das tabelas
    itens = relationship("ItemPedido", back_populates="produto")
    
    def __repr__(self):
        return f"<IdProduto: {self.id}, Nome do Produto: {self.nome_produto}, Preço do Produto: R$ {self.preco}, Estoque={self.estoque}>"
   
    # Criar a classe: PEDIDO e PEDIDOITEM
    
class Pedido(Base): 
    __tablename__ = "Pedidos"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("Clientes.id"), nullable=False)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    status = Column(String(120), nullable=False, default="Aberto")

    # relacionamento: um pedido pertence a um cliente
    cliente = relationship("Cliente", back_populates="pedidos")
    
    # relacionamento: um pedido pode ter muitos itens de pedido
    itens = relationship("ItemPedido", back_populates="pedido", cascade="all, delete-orphan")

    def total(self):
        return sum(item.quantidade * item.preco_unitario for item in self.itens)
        #return f"<PedidoId={self.id}, ClienteId={self.cliente_id}, DataPedido={self.data_pedido}, Status={self.status}>"
    def __repr__(self):
        return f"<PedidoId={self.id}, ClienteId={self.cliente_id}, DataPedido={self.data_criacao}, Status={self.status}, Total=R$ {self.total()}>"  

class ItemPedido(Base):
    __tablename__ = "ItensPedido"

    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("Pedidos.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("Produtos.id"), nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)

    __table_args__ = (
        CheckConstraint('quantidade > 0', name='ck_quantidade_itempedido'),
        CheckConstraint('preco_unitario >= 0', name='ck_preco_unitario_itempedido'),
    )

    # relacionamento: um item de pedido pertence a um pedido
    pedido = relationship("Pedido", back_populates="itens")
    
    # relacionamento: um item de pedido refere-se a um produto
    produto = relationship("Produto", back_populates="itens")

    def __repr__(self):
        return f"<ItemPedidoId={self.id}, PedidoId={self.pedido_id}, ProdutoId={self.produto_id}, Quantidade={self.quantidade}, PrecoUnitario=R$ {self.preco_unitario}>"
    
    # ========== conexões e sessões
    
    def get_engine(db_url: str = "sqlite:///loja_jogos.db"):
        return create_engine(db_url, echo=False, future=True)
    
    def create_session(db_url : str = "sqlite:///loja_jogos.db")
    engine = get_engine(db_url)
    Base.metadata.create_all(engine) 
    SessionLocal = sessionmaker(bind=engine, autolush=False, autocommit=False, future=True)
    return SessionLocal