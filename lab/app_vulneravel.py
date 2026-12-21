"""
AVISO: Código EXCLUSIVAMENTE para fins educacionais em ambiente de laboratório local.
Este arquivo contém uma vulnerabilidade INTENCIONAL de SQL Injection (concatenação direta).
NÃO use este código em produção.
"""

import sqlite3


def criar_banco_lab() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cur.execute("INSERT INTO users (username, password) VALUES ('estudante', 'senha-lab-123')")
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str) -> bool:
    cur = conn.cursor()
    # Vulnerável: junta diretamente o que a pessoa digitou dentro do comando SQL.
    query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{password}'"
    cur.execute(query)
    return cur.fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco_lab()
    print("Login válido:", login(conn, "estudante", "senha-lab-123"))
    print("Login inválido:", login(conn, "estudante", "errada"))
    print("Teste didático SQLi:", login(conn, "' OR '1'='1' -- ", "qualquer"))
    conn.close()
