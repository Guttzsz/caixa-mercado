from database import conectar


def buscar_produto_por_codigo(codigo_barra):
    """
    Busca um produto no banco pelo código de barras.
    Retorna um dicionário com os dados do produto, ou None se não encontrar.

    É essa função que vai rodar toda vez que o operador "passar"
    um produto no caixa (digitar ou ler o código de barras).
    """
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT id, codigo_barra, nome, preco, estoque FROM mercado WHERE codigo_barra = %s",
            (codigo_barra,)
        )
        resultado = cursor.fetchone()
        cursor.close()
    finally:
        conexao.close()

    if resultado is None:
        return None

    # Transformamos a linha (tupla) do banco em um dicionário,
    # que é bem mais fácil de usar no resto do código
    produto = {
        "id": resultado[0],
        "codigo_barra": resultado[1],
        "nome": resultado[2],
        "preco": float(resultado[3]),
        "estoque": resultado[4]
    }
    return produto


# Teste rápido: só roda se você executar este arquivo diretamente
# (python produtos.py), não quando ele for importado por outro arquivo
if __name__ == "__main__":
    codigo_teste = "7891000100103"  # código do "Arroz 5kg" do exemplo
    produto = buscar_produto_por_codigo(codigo_teste)

    if produto:
        print("Produto encontrado:")
        print(produto)
    else:
        print(f"Nenhum produto encontrado com o código {codigo_teste}")