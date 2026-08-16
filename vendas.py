from database import conectar
from carrinho import calcular_total


def finalizar_venda(carrinho):
    """
    Grava a venda no banco de dados:
    1. Cria uma linha em 'vendas' com o total.
    2. Cria uma linha em 'itens_venda' para cada item do carrinho.
    3. Desconta a quantidade vendida do estoque em 'mercado'.

    Tudo isso acontece dentro de UMA transação: ou tudo dá certo
    e é salvo (commit), ou se algo falhar no meio, nada é salvo
    (rollback) — assim nunca ficamos com uma venda "pela metade".
    """
    if not carrinho:
        print("Carrinho vazio, nada para finalizar.")
        return None

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        total = calcular_total(carrinho)

        # 1. Cria o "cabeçalho" da venda e pega o id gerado automaticamente
        cursor.execute(
            "INSERT INTO vendas (total) VALUES (%s) RETURNING id",
            (total,)
        )
        venda_id = cursor.fetchone()[0]

        # 2. Para cada item do carrinho, grava em itens_venda e desconta o estoque
        for item in carrinho:
            cursor.execute(
                """INSERT INTO itens_venda (venda_id, produto_id, quantidade, preco_unitario, subtotal)
                   VALUES (%s, %s, %s, %s, %s)""",
                (venda_id, item["produto_id"], item["quantidade"],
                 item["preco_unitario"], item["subtotal"])
            )

            cursor.execute(
                "UPDATE mercado SET estoque = estoque - %s WHERE id = %s",
                (item["quantidade"], item["produto_id"])
            )

        conexao.commit()  # confirma todas as mudanças de uma vez
        print(f"Venda #{venda_id} finalizada com sucesso! Total: R$ {total:.2f}")
        return venda_id

    except Exception as erro:
        conexao.rollback()  # desfaz tudo se algo deu errado no meio do caminho
        print(f"Erro ao finalizar venda: {erro}")
        return None

    finally:
        cursor.close()
        conexao.close()


# Teste rápido: monta um carrinho e finaliza a venda de verdade no banco
if __name__ == "__main__":
    from carrinho import criar_carrinho, adicionar_item, exibir_carrinho

    carrinho = criar_carrinho()
    adicionar_item(carrinho, "7891000100103", 2)
    adicionar_item(carrinho, "7891000100202", 1)
    exibir_carrinho(carrinho)

    finalizar_venda(carrinho)