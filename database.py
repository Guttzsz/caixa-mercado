import psycopg2
from config import DB_CONFIG


def conectar():
    """
    Abre e retorna uma conexão com o banco de dados PostgreSQL.
    Toda função que precisar falar com o banco vai chamar essa função primeiro.
    """
    conexao = psycopg2.connect(**DB_CONFIG)
    return conexao