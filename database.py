import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456Gg@',  # sua senha
    'database': 'petshop_db'
}

def get_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None


# 👇 TESTE DE CONEXÃO
if __name__ == "__main__":
    conn = get_connection()

    if conn:
        print("Conexão com MySQL bem-sucedida!")
        conn.close()
    else:
        print("Falha na conexão.")