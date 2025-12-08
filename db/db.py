import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# pega o diretório raiz do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# constrói caminho ABSOLUTO para o banco
DB_PATH = os.path.join(BASE_DIR, "data", "mercado.db")

# cria URL do SQLite usando caminho absoluto
DATABASE_URL = f"sqlite:///{DB_PATH}"

# cria engine do SQLAlchemy
engine = create_engine(DATABASE_URL, echo=False)

# cria session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# classe base do SQLAlchemy
Base = declarative_base()
