import os
import json
import pandas as pd
import requests
from bs4 import BeautifulSoup

from ..db.db import SessionLocal
from ..db.models import Cliente, Produto




# caminho dos arquivos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMINHO_CLIENTES = os.path.join(BASE_DIR, "data", "clientes.json")
CAMINHO_PRODUTOS_CSV = os.path.join(BASE_DIR, "data", "produtos.csv")

URL_PRODUTOS = "https://pedrovncs.github.io/lindosprecos/produtos.html"


# -------------------------------------------------------------
# 1 função para carregar clientes.json no banco
# -------------------------------------------------------------
def carregar_clientes_para_bd(caminho_json: str):
    # abre uma sessão do banco
    session = SessionLocal()

    try:
        # abre o arquivo json contendo os clientes
        with open(caminho_json, "r", encoding="utf-8") as f:
            clientes = json.load(f)

        # percorre cada cliente do arquivo
        for c in clientes:
            existente = session.query(Cliente).filter_by(id_cliente=c["id_cliente"]).first()

            # se o cliente já existe, não recria
            if existente:
                continue

            novo = Cliente(
                id_cliente=c["id_cliente"],
                nome=c["nome"]
            )
            session.add(novo)

        # salva no banco
        session.commit()
        print(f"{len(clientes)} clientes carregados com sucesso.")

    except Exception as e:
        print(f"erro ao carregar clientes: {e}")

    finally:
        session.close()


# -------------------------------------------------------------
# 2 função de scraping para extrair produtos do site e salvar em CSV
# -------------------------------------------------------------
def scraping_para_csv(url: str, destino_csv: str) -> bool:
    try:
        # tenta acessar a página dos produtos
        resposta = requests.get(url, timeout=8)

        # verifica se a resposta funcionou
        if resposta.status_code != 200:
            print(f"falha ao acessar a página de produtos (código {resposta.status_code})")
            return False

        # cria o parser do HTML
        soup = BeautifulSoup(resposta.text, "html.parser")

        # seleciona todos os cards de produtos pela classe usada no HTML
        blocos = soup.select("div.product-card")

        if not blocos:
            print("nenhum produto foi encontrado no HTML do site.")
            return False

        registros = []

        # percorre cada bloco encontrado no HTML
        for idx, bloco in enumerate(blocos, start=1):

            # pega o título do card
            titulo = bloco.find("h5", class_="card-title")
            nome = titulo.get_text(strip=True) if titulo else f"Produto {idx}"

            # pega o preço
            preco_tag = bloco.find("p", class_="card-price")
            if preco_tag and preco_tag.has_attr("data-preco"):
                preco_br = preco_tag["data-preco"].replace("R$", "").strip()
                preco_valor = float(preco_br.replace(",", "."))
            else:
                preco_valor = 0.0

            # pega a quantidade disponível
            qtd_tag = bloco.find("p", attrs={"data-qtd": True})
            if qtd_tag and qtd_tag.has_attr("data-qtd"):
                qtd_valor = int(qtd_tag["data-qtd"])
            else:
                qtd_valor = 0

            # adiciona o registro de produtos
            registros.append({
                "nome": nome,
                "quantidade": qtd_valor,
                "preco": preco_valor
            })

        # se nada foi extraído
        if not registros:
            print("nenhum produto válido pôde ser extraído.")
            return False

        # garante que o diretório existe
        os.makedirs(os.path.dirname(destino_csv), exist_ok=True)

        # cria dataframe e salva  CSV
        df = pd.DataFrame(registros)
        df.to_csv(destino_csv, index=False, encoding="utf-8")

        print(f"{len(registros)} produtos extraídos e salvos em {destino_csv}")
        return True

    except Exception as erro:
        print(f"erro durante o scraping: {erro}")
        return False


# -------------------------------------------------------------
# 3 função que lê o CSV e salva no banco 
# -------------------------------------------------------------
def importar_produtos_para_bd(caminho_csv: str):
    session = SessionLocal()

    try:
        df = pd.read_csv(caminho_csv)

        for _, linha in df.iterrows():
            existente = session.query(Produto).filter_by(nome=linha["nome"]).first()

            if existente:
                # atualiza quantidade se produto já existe
                existente.quantidade = linha["quantidade"]
                existente.preco = linha["preco"]
            else:
                # cria novo produto
                novo = Produto(
                    nome=linha["nome"],
                    quantidade=int(linha["quantidade"]),
                    preco=float(linha["preco"])
                )
                session.add(novo)

        session.commit()
        print(f"{len(df)} produtos importados para o banco.")

    except Exception as e:
        print(f"erro ao importar produtos: {e}")

    finally:
        session.close()


# -------------------------------------------------------------
# 4 fluxo principal do script
# -------------------------------------------------------------
def main():
    print("carregando clientes...")
    carregar_clientes_para_bd(CAMINHO_CLIENTES)

    print("coletando produtos do site...")
    scraping_para_csv(URL_PRODUTOS, CAMINHO_PRODUTOS_CSV)

    print("importando produtos para o banco...")
    importar_produtos_para_bd(CAMINHO_PRODUTOS_CSV)

    print("processo concluído.")


# chama o main se o script for executado diretamente
if __name__ == "__main__":
    main()
