import os   
import pandas as pd  
from ..db.db import SessionLocal  # importa a conexão com o banco
from ..db.models import Fornecedor, ProdutoFornecedor, Produto  

# define a pasta base do projeto usando o caminho deste arquivo
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# define o caminho da pasta data 
DATA_DIR = os.path.join(BASE_DIR, "data")

# define o caminho completo do arquivo 
XLSX_PATH = os.path.join(DATA_DIR, "fornecedores.xlsx")


def carregar_fornecedores(xlsx_path: str):
    # cria uma sessão para conversar com o banco
    session = SessionLocal()

    try:
        # tenta abrir a aba "fornecedores" da planilha
        df = pd.read_excel(xlsx_path, sheet_name="fornecedores")
    except Exception as e:
        # se der erro, avisa e encerra a sessão
        print(f"erro ao ler a planilha: {e}")
        session.close()
        return

    # percorre cada linha da planilha
    for _, row in df.iterrows():

        # pega o id do fornecedor, caso exista
        idf = int(row["id_fornecedor"]) if "id_fornecedor" in row and not pd.isna(row["id_fornecedor"]) else None
        
        # pega o nome do fornecedor, se existir
        nome = str(row["nome"]) if "nome" in row and not pd.isna(row["nome"]) else None

        # se não houver nome na linha, ignora
        if nome is None:
            continue

        # se veio id, tenta achar no banco pelo id
        if idf is not None:
            existente = session.query(Fornecedor).filter_by(id_fornecedor=idf).first()
        else:
            # se não veio id, tenta achar pelo nome
            existente = session.query(Fornecedor).filter_by(nome=nome).first()

        # se já existe, apenas atualiza o nome
        if existente:
            existente.nome = nome
            session.add(existente)
        else:
            # se não existe, cria um novo
            novo = Fornecedor(id_fornecedor=idf, nome=nome) if idf is not None else Fornecedor(nome=nome)
            session.add(novo)

    try:
        # tenta salvar as alterações no banco
        session.commit()
        print("fornecedores carregados com sucesso.")
    except Exception as e:
        # se der erro, desfaz tudo
        session.rollback()
        print("erro ao inserir fornecedores:", e)
    finally:
        session.close()


def carregar_produto_fornecedor(xlsx_path: str):
    # abre nova sessão com o banco
    session = SessionLocal()

    try:
        # tenta carregar a aba "produtos-fornecedores"
        df = pd.read_excel(xlsx_path, sheet_name="produtos-fornecedores")
    except Exception as e:
        # se não achar a aba, avisa e sai
        print(f"erro ao ler aba produtos-fornecedores: {e}")
        session.close()
        return

    # percorre cada linha da aba
    for _, row in df.iterrows():

        # pega id do produto
        idp = int(row["id_produto"]) if "id_produto" in row and not pd.isna(row["id_produto"]) else None
        # pega id do fornecedor
        idf = int(row["id_fornecedor"]) if "id_fornecedor" in row and not pd.isna(row["id_fornecedor"]) else None

        # se faltar algum dos dois, a linha não serve
        if idp is None or idf is None:
            continue

        # verifica se o produto existe no banco
        produto = session.query(Produto).filter_by(id_produto=idp).first()

        if not produto:
            # se o produto não existir, avisa e ignora a linha
            print(f"aviso: produto id {idp} não encontrado; pulei essa linha.")
            continue

        # verifica se a relação já existe no banco
        existente = session.query(ProdutoFornecedor).filter_by(id_produto=idp, id_fornecedor=idf).first()

        if existente:
            # se já existe, não faz nada
            continue

        # cria a relação produto-fornecedor nova
        vinc = ProdutoFornecedor(id_produto=idp, id_fornecedor=idf)
        session.add(vinc)

    try:
        # salva alterações no banco
        session.commit()
        print("produto_fornecedor carregados com sucesso.")
    except Exception as e:
        # desfaz em caso de erro
        session.rollback()
        print("erro ao inserir produto_fornecedor:", e)
    finally:
        session.close()


def main():
    # verifica se o arquivo existe
    if not os.path.exists(XLSX_PATH):
        print(f"arquivo {XLSX_PATH} não encontrado. coloque fornecedores.xlsx em data/")
        return

    # chama carregamento dos fornecedores
    print("carregando fornecedores...")
    carregar_fornecedores(XLSX_PATH)

    # chama carregamento das relações produto-fornecedor
    print("carregando produtos-fornecedores...")
    carregar_produto_fornecedor(XLSX_PATH)


# permite rodar o arquivo diretamente pelo terminal
if __name__ == "__main__":
    main()
