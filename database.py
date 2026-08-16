import os
import psycopg2
from config import DB_CONFIG


def conectar():
    """
    Abre e retorna uma conexão com o banco de dados PostgreSQL.
    Toda função que precisar falar com o banco vai chamar essa função primeiro.

    Se a variável de ambiente DATABASE_URL estiver definida (padrão usado por
    Render, Railway, Heroku, etc.), ela tem prioridade sobre DB_CONFIG.
    """
    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        return psycopg2.connect(database_url)
    return psycopg2.connect(**DB_CONFIG)


def inicializar_banco():
    """
    Cria as tabelas do sistema caso ainda não existam, e insere produtos de
    exemplo se a tabela 'mercado' estiver vazia. É seguro chamar isso toda
    vez que a aplicação inicia — só faz algo na primeira vez.
    """
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mercado (
            id SERIAL PRIMARY KEY,
            codigo_barra VARCHAR(20) NOT NULL UNIQUE,
            nome VARCHAR(100) NOT NULL,
            preco NUMERIC(10, 2) NOT NULL,
            estoque INTEGER NOT NULL DEFAULT 0,
            criado_em TIMESTAMP NOT NULL DEFAULT now()
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
            id SERIAL PRIMARY KEY,
            data_hora TIMESTAMP NOT NULL DEFAULT now(),
            total NUMERIC(10, 2) NOT NULL DEFAULT 0
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_venda (
            id SERIAL PRIMARY KEY,
            venda_id INTEGER NOT NULL REFERENCES vendas(id),
            produto_id INTEGER NOT NULL REFERENCES mercado(id),
            quantidade INTEGER NOT NULL,
            preco_unitario NUMERIC(10, 2) NOT NULL,
            subtotal NUMERIC(10, 2) NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM mercado")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO mercado (codigo_barra, nome, preco, estoque) VALUES
                ('7891000100103', 'Arroz 5kg', 24.90, 50),
                ('7891000100202', 'Feijão 1kg', 8.50, 80),
                ('7891000100301', 'Óleo de Soja 900ml', 7.30, 60),
                ('7891000100400', 'Açúcar 1kg', 4.20, 100),
                ('7891000100509', 'Café 500g', 15.90, 40)
        """)

    conexao.commit()
    cursor.close()
    conexao.close()
