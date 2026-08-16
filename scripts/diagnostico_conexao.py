"""Script manual para checar se a conexão com o banco está OK.
Rode com: python scripts/diagnostico_conexao.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("SELECT current_database();")
print("Banco conectado:", cursor.fetchone()[0])

cursor.execute("SELECT inet_server_port();")
print("Porta do servidor:", cursor.fetchone()[0])

cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';")
print("Tabelas encontradas:", [linha[0] for linha in cursor.fetchall()])

cursor.close()
conexao.close()
