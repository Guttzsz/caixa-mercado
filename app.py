from flask import Flask, render_template, request, redirect, url_for
from carrinho import criar_carrinho, adicionar_item, calcular_total
from vendas import finalizar_venda
from database import inicializar_banco

app = Flask(__name__)
inicializar_banco()

# O carrinho fica guardado aqui, em memória, enquanto o programa está rodando.
# Como é um sistema de UM caixa só, isso é suficiente por enquanto.
carrinho = criar_carrinho()
mensagem = ""  # usada para avisos tipo "produto não encontrado"


@app.route("/")
def index():
    """Mostra a tela principal do caixa: campo de código de barras + carrinho atual."""
    global mensagem
    total = calcular_total(carrinho)
    msg = mensagem
    mensagem = ""  # a mensagem só aparece uma vez, depois some
    return render_template("index.html", carrinho=carrinho, total=total, mensagem=msg)


@app.route("/adicionar", methods=["POST"])
def adicionar():
    """Recebe o código de barras digitado no formulário e adiciona ao carrinho."""
    global mensagem
    codigo = request.form.get("codigo_barra", "").strip()

    try:
        quantidade = int(request.form.get("quantidade", 1))
    except ValueError:
        quantidade = 0

    if quantidade < 1:
        mensagem = "Quantidade inválida."
    elif codigo:
        resultado = adicionar_item(carrinho, codigo, quantidade)
        if resultado is None:
            mensagem = f"Produto '{codigo}' não encontrado ou sem estoque suficiente."

    return redirect(url_for("index"))


@app.route("/finalizar", methods=["POST"])
def finalizar():
    """Grava a venda no banco, desconta o estoque, e esvazia o carrinho."""
    global carrinho, mensagem
    if not carrinho:
        mensagem = "Carrinho vazio."
        return redirect(url_for("index"))

    venda_id = finalizar_venda(carrinho)
    if venda_id:
        mensagem = f"Venda #{venda_id} finalizada com sucesso!"
        carrinho = criar_carrinho()  # começa um carrinho novo, vazio
    else:
        mensagem = "Erro ao finalizar a venda. Tente novamente."

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
