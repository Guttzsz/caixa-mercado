# Caixa de Mercado

Sistema simples de ponto de venda (PDV) para um caixa único, feito com Flask e PostgreSQL. O operador digita o código de barras do produto, o sistema busca preço e estoque no banco, monta o carrinho e, ao finalizar, grava a venda e desconta o estoque — tudo em uma única transação.

## Funcionalidades

- Adicionar produto ao carrinho pelo código de barras
- Ajuste automático de quantidade quando o mesmo produto é lido de novo
- Cálculo do total em tempo real
- Finalização da venda: grava `vendas` + `itens_venda` e desconta `estoque` em `mercado`
- Validação de estoque insuficiente e de entradas inválidas

## Estrutura do projeto

```
app.py                       # Rotas Flask (tela do caixa, adicionar item, finalizar venda)
carrinho.py                  # Lógica do carrinho em memória (adicionar item, calcular total)
produtos.py                  # Busca de produto por código de barras no banco
vendas.py                    # Grava a venda e desconta estoque, dentro de uma transação
database.py                  # Abre a conexão com o PostgreSQL
config.py                    # Lê as credenciais do banco a partir de variáveis de ambiente
schema.sql                   # Script para criar as tabelas do zero
scripts/
  diagnostico_conexao.py     # Script manual para checar se a conexão com o banco está OK
  listar_produtos.py         # Script manual para listar os produtos cadastrados
templates/index.html         # Tela do caixa
static/style.css             # Estilo da tela
```

## Pré-requisitos

- Python 3.10+
- PostgreSQL rodando localmente (ou acessível pela rede)

## Como rodar

1. Instale as dependências:

   ```
   pip install -r requirements.txt
   ```

2. Crie o banco de dados e as tabelas usando o `schema.sql`:

   ```
   psql -U postgres -d postgres -f schema.sql
   ```

   (o script já insere alguns produtos de exemplo para testar)

3. Copie `.env.example` para `.env` e preencha com as credenciais do seu banco:

   ```
   copy .env.example .env
   ```

4. Rode a aplicação:

   ```
   python app.py
   ```

5. Acesse **http://127.0.0.1:5000** no navegador.

## Banco de dados

Três tabelas (veja `schema.sql` para os detalhes completos):

- **mercado** — produtos: código de barras, nome, preço, estoque
- **vendas** — cabeçalho de cada venda: data/hora, total
- **itens_venda** — itens de cada venda, com chave estrangeira para `vendas` e `mercado`

## Scripts de diagnóstico

Úteis para checar a conexão com o banco sem precisar subir o servidor web:

```
python scripts/diagnostico_conexao.py
python scripts/listar_produtos.py
```
