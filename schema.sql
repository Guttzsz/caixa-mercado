-- Estrutura do banco de dados do sistema de caixa.
-- Rode este script em um banco PostgreSQL vazio para recriar as tabelas usadas pelo projeto.

CREATE TABLE mercado (
    id SERIAL PRIMARY KEY,
    codigo_barra VARCHAR(20) NOT NULL UNIQUE,
    nome VARCHAR(100) NOT NULL,
    preco NUMERIC(10, 2) NOT NULL,
    estoque INTEGER NOT NULL DEFAULT 0,
    criado_em TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE vendas (
    id SERIAL PRIMARY KEY,
    data_hora TIMESTAMP NOT NULL DEFAULT now(),
    total NUMERIC(10, 2) NOT NULL DEFAULT 0
);

CREATE TABLE itens_venda (
    id SERIAL PRIMARY KEY,
    venda_id INTEGER NOT NULL REFERENCES vendas(id),
    produto_id INTEGER NOT NULL REFERENCES mercado(id),
    quantidade INTEGER NOT NULL,
    preco_unitario NUMERIC(10, 2) NOT NULL,
    subtotal NUMERIC(10, 2) NOT NULL
);

-- Alguns produtos de exemplo para testar o sistema
INSERT INTO mercado (codigo_barra, nome, preco, estoque) VALUES
    ('7891000100103', 'Arroz 5kg', 24.90, 50),
    ('7891000100202', 'Feijão 1kg', 8.50, 80),
    ('7891000100301', 'Óleo de Soja 900ml', 7.30, 60),
    ('7891000100400', 'Açúcar 1kg', 4.20, 100),
    ('7891000100509', 'Café 500g', 15.90, 40);
