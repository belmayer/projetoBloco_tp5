import sqlite3
import os

# pega o diretório raiz do projeto 
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# monta o caminho ABSOLUTO 
DB_PATH = os.path.join(BASE_DIR, "data", "mercado.db")

SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")

def create_database():
    # abre o arquivo schema.sql e lê seu conteúdo
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()

    # conecta ao banco usando o caminho ABSOLUTO definido acima
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # executa todo o SQL que cria as tabelas
    cursor.executescript(schema)

    # aplica as mudanças
    conn.commit()
    conn.close()

    # confirma onde o banco foi criado
    print(f"Banco criado em {DB_PATH}")

if __name__ == "__main__":
    create_database()
