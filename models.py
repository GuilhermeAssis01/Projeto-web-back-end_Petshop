from database import get_connection


# ==================== PRODUTOS ====================

def cadastrar_produto(nome, preco, quantidade_estoque):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO produtos (nome, preco, quantidade_estoque) VALUES (%s, %s, %s)",
        (nome, preco, quantidade_estoque)
    )
    conn.commit()
    produto_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return produto_id


def listar_produtos():
    """Retorna todos os produtos em ordem alfabética."""
    conn = get_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM produtos ORDER BY nome ASC")
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return produtos


def buscar_produto(produto_id):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))
    produto = cursor.fetchone()
    cursor.close()
    conn.close()
    return produto


def atualizar_estoque(produto_id, nova_quantidade):
    conn = get_connection()
    if not conn:
        return False
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE produtos SET quantidade_estoque = %s WHERE id = %s",
        (nova_quantidade, produto_id)
    )
    conn.commit()
    affected = cursor.rowcount
    cursor.close()
    conn.close()
    return affected > 0


# ==================== VENDAS ====================

def registrar_venda(produto_id, quantidade):
    """Registra uma venda: verifica estoque, calcula total, atualiza estoque."""
    produto = buscar_produto(produto_id)
    if not produto:
        return None, "Produto não encontrado"

    if produto['quantidade_estoque'] < quantidade:
        return None, f"Estoque insuficiente. Disponível: {produto['quantidade_estoque']}"

    total = float(produto['preco']) * quantidade

    conn = get_connection()
    if not conn:
        return None, "Erro de conexão"

    cursor = conn.cursor()
    try:
        # Registra a venda
        cursor.execute(
            "INSERT INTO vendas (produto_id, quantidade, total) VALUES (%s, %s, %s)",
            (produto_id, quantidade, total)
        )
        # Atualiza o estoque
        novo_estoque = produto['quantidade_estoque'] - quantidade
        cursor.execute(
            "UPDATE produtos SET quantidade_estoque = %s WHERE id = %s",
            (novo_estoque, produto_id)
        )
        conn.commit()
        venda_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return {
            'venda_id': venda_id,
            'produto': produto['nome'],
            'quantidade': quantidade,
            'preco_unitario': float(produto['preco']),
            'total': total,
            'estoque_restante': novo_estoque
        }, None
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return None, str(e)


def listar_vendas():
    conn = get_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT v.id, p.nome AS produto, v.quantidade, v.total, v.data_venda
        FROM vendas v
        JOIN produtos p ON v.produto_id = p.id
        ORDER BY v.data_venda DESC
    """)
    vendas = cursor.fetchall()
    cursor.close()
    conn.close()
    return vendas
from database import get_connection


# ==================== PRODUTOS ====================

def cadastrar_produto(nome, preco, quantidade):
    conn = get_connection()
    if not conn:
        return None

    try:
        cursor = conn.cursor()
        sql = """
            INSERT INTO produtos (nome, preco, quantidade_estoque)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (nome, preco, quantidade))
        conn.commit()

        produto_id = cursor.lastrowid
        return produto_id

    except Exception as e:
        print(f"Erro ao cadastrar produto: {e}")
        return None

    finally:
        cursor.close()
        conn.close()


def listar_produtos():
    conn = get_connection()
    if not conn:
        return []

    try:
        cursor = conn.cursor(dictionary=True)

        sql = "SELECT * FROM produtos ORDER BY nome ASC"
        cursor.execute(sql)

        produtos = cursor.fetchall()
        return produtos

    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
        return []

    finally:
        cursor.close()
        conn.close()


def buscar_produto(produto_id):
    conn = get_connection()
    if not conn:
        return None

    try:
        cursor = conn.cursor(dictionary=True)

        sql = "SELECT * FROM produtos WHERE id = %s"
        cursor.execute(sql, (produto_id,))

        produto = cursor.fetchone()
        return produto

    except Exception as e:
        print(f"Erro ao buscar produto: {e}")
        return None

    finally:
        cursor.close()
        conn.close()


# ==================== VENDAS ====================

def registrar_venda(produto_id, quantidade):
    conn = get_connection()
    if not conn:
        return None, "Erro de conexão"

    try:
        cursor = conn.cursor(dictionary=True)

        # Verifica se produto existe
        cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))
        produto = cursor.fetchone()

        if not produto:
            return None, "Produto não encontrado"

        # Verifica estoque
        if produto['quantidade_estoque'] < quantidade:
            return None, "Estoque insuficiente"

        total = float(produto['preco']) * quantidade

        # Atualiza estoque
        novo_estoque = produto['quantidade_estoque'] - quantidade
        cursor.execute(
            "UPDATE produtos SET quantidade_estoque = %s WHERE id = %s",
            (novo_estoque, produto_id)
        )

        # Registra venda
        cursor.execute("""
            INSERT INTO vendas (produto_id, quantidade, total)
            VALUES (%s, %s, %s)
        """, (produto_id, quantidade, total))

        conn.commit()

        venda_id = cursor.lastrowid

        return {
            "id": venda_id,
            "produto_id": produto_id,
            "quantidade": quantidade,
            "total": total
        }, None

    except Exception as e:
        print(f"Erro ao registrar venda: {e}")
        return None, "Erro interno"

    finally:
        cursor.close()
        conn.close()


def listar_vendas():
    conn = get_connection()
    if not conn:
        return []

    try:
        cursor = conn.cursor(dictionary=True)

        sql = """
            SELECT v.id, v.produto_id, p.nome AS produto_nome,
                   v.quantidade, v.total, v.data_venda
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            ORDER BY v.data_venda DESC
        """

        cursor.execute(sql)
        vendas = cursor.fetchall()

        return vendas

    except Exception as e:
        print(f"Erro ao listar vendas: {e}")
        return []

    finally:
        cursor.close()
        conn.close()