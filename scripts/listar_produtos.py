"""Script manual para listar os produtos cadastrados na tabela 'mercado'.
Rode com: python scripts/listar_produtos.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("SELECT id, codigo_barra, nome, preco, estoque FROM mercado ORDER BY id")
produtos = cursor.fetchall()

for produto in produtos:
    print(produto)

cursor.close()
conexao.close()
