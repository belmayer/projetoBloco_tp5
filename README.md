# Sistema Mercado – Projeto de Bloco

Este projeto implementa um sistema completo de gerenciamento de um mercado, composto pelos módulos **Caixa**, **SIG**, **Carga Inicial**, e **Consultas**.  
Toda a solução segue a modelagem conceitual, lógica e física definida no TP5.

---

## ▶️ Como Executar o Sistema

**1. Vá para a pasta imediatamente acima de `projeto_tp5`:**

cd /Users/seu_usuario/Documents

---

**2. Rode o sistema assim:**

python3 -m projeto_tp5.main

---

## Módulo Caixa

Funcionalidades:

- iniciar compra  
- adicionar itens  
- validar estoque  
- calcular subtotal e total  
- atualizar estoque  
- emitir nota fiscal  
- registrar compra no banco  

O módulo Caixa utiliza:
- SQLite  
- SQLAlchemy  
- cálculos internos  
- nota fiscal formatada  

---

## Módulo SIG

O SIG permite gerenciar:

### Clientes
- listar clientes  
- listar clientes que nunca compraram  
- listar clientes com total gasto  
- histórico de compras  
- nota fiscal de compras anteriores  
- top clientes (quem mais compra / mais gasta)

### Produtos e Fornecedores
- cadastrar produto  
- editar produto  
- remover produto  
- listar produtos  
- associar fornecedor ↔ produto  
- listar fornecedores de um produto  

### Consultas e Relatórios
Inclui:

- produtos mais vendidos  
- produtos nunca vendidos  
- estoque crítico  
- faturamento total  
- faturamento por dia  
- top 3 clientes  
- fornecedores e seus produtos  
- produtos por fornecedor  

---

## Carga de Dados

### JSON (Clientes)
Carregado automaticamente por `carga_inicial.py`.

### Web Scraping (Produtos)
Utiliza BeautifulSoup e Requests  
Gera: `data/produtos.csv`

### Excel (Fornecedores)
Arquivo com abas:
- `fornecedores`
- `produtos-fornecedores`

Carregado pelo módulo SIG.

---

## Banco de Dados
Implementado em SQLite com SQLAlchemy ORM.

Tabelas:

- cliente  
- compra  
- item  
- produto  
- fornecedor  
- produto_fornecedor  

Com relacionamentos 1:N e N:N conforme modelagem conceitual.

---

## Requisitos Atendidos

O projeto cumpre todos os tópicos do TP5, incluindo:

- modelagem conceitual, lógica e física  
- criação e carga do banco  
- caixa funcional  
- sig completo (clientes, produtos, relatórios)  
- consultas avançadas  
- estrutura modular  
- boas práticas de programação  

---

## Relatório Final (PDF)

O documento **TP5_Relatorio_Final.pdf** está incluído na entrega e contém:

- descrição do banco  
- modelagem  
- critérios atendidos  
- resumo dos módulos  

---

