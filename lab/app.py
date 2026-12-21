"""
Versão CORRIGIDA do exemplo de laboratório (consulta parametrizada).

Mitiga SQL Injection separando o comando SQL dos dados informados pelo usuário.
Observação: em aplicações reais, senhas também devem ser armazenadas com hash seguro
(ex.: Argon2 ou bcrypt), nunca em texto puro.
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
    # Seguro contra SQL Injection: placeholders (?) separam estrutura SQL dos dados.
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    cur.execute(query, (username, password))
    return cur.fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco_lab()
    print("Login válido:", login(conn, "estudante", "senha-lab-123"))
    print("Login inválido:", login(conn, "estudante", "errada"))
    print("Teste didático SQLi:", login(conn, "' OR '1'='1' -- ", "qualquer"))
    conn.close()
