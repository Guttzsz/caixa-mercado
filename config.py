"""Configuração de conexão com o banco de dados PostgreSQL.

As credenciais são lidas de variáveis de ambiente. Copie .env.example para .env
e preencha com os dados do seu banco local — o .env nunca é versionado no git.
"""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv é opcional; sem ele, só usamos variáveis de ambiente já existentes

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": os.environ.get("DB_PORT", "5432"),
    "dbname": os.environ.get("DB_NAME", "postgres"),
    "user": os.environ.get("DB_USER", "postgres"),
    "password": os.environ.get("DB_PASSWORD", ""),
}
