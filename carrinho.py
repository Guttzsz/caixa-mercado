from produtos import buscar_produto_por_codigo


def criar_carrinho():
    """
    Um carrinho é simplesmente uma lista vazia no início.
    Cada item que entrar nele vai ser um dicionário com:
    produto_id, nome, preco_unitario, quantidade, subtotal
    """
    return []


def adicionar_item(carrinho, codigo_barra, quantidade=1):
    """
    Busca o produto pelo código de barras e adiciona ao carrinho.
    Se o produto já estiver no carrinho, apenas soma a quantidade
    (em vez de criar uma linha duplicada).
    Retorna o próprio carrinho atualizado, ou None se o produto não existir.
    """
    produto = buscar_produto_por_codigo(codigo_barra)

    if produto is None:
        print(f"Produto com código {codigo_barra} não encontrado.")
        return None

    if produto["estoque"] < quantidade:
        print(f"Estoque insuficiente para {produto['nome']}. Disponível: {produto['estoque']}")
        return None

    # Verifica se esse produto já está no carrinho
    for item in carrinho:
        if item["produto_id"] == produto["id"]:
            item["quantidade"] += quantidade
            item["subtotal"] = item["quantidade"] * item["preco_unitario"]
            return carrinho

    # Se não estava, adiciona como um item novo
    novo_item = {
        "produto_id": produto["id"],
        "nome": produto["nome"],
        "preco_unitario": produto["preco"],
        "quantidade": quantidade,
        "subtotal": produto["preco"] * quantidade
    }
    carrinho.append(novo_item)
    return carrinho


def calcular_total(carrinho):
    """Soma o subtotal de todos os itens do carrinho."""
    return sum(item["subtotal"] for item in carrinho)


def exibir_carrinho(carrinho):
    """Mostra o carrinho formatado no terminal (útil para testar)."""
    print("\n--- CARRINHO ---")
    for item in carrinho:
        print(f"{item['quantidade']}x {item['nome']} - R$ {item['subtotal']:.2f}")
    print(f"TOTAL: R$ {calcular_total(carrinho):.2f}")
    print("----------------\n")


# Teste rápido
if __name__ == "__main__":
    carrinho = criar_carrinho()
    adicionar_item(carrinho, "7891000100103", 2)  # 2x Arroz
    adicionar_item(carrinho, "7891000100202", 1)  # 1x Feijão
    exibir_carrinho(carrinho)