"""
app.py - Login VULNERAVEL de laboratorio (NAO use em producao).

Este arquivo existe so para testar a skill de analise de vulnerabilidades
do DIO Agent. A consulta SQL e montada juntando o texto digitado pela
pessoa, o que permite SQL Injection.

Como rodar:  python lab/app.py
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'admin123')")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('maria', 'senha@2024')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # FALHA: a entrada do usuario vai direto para dentro do SQL
    query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    print("[debug] SQL executado:", query)
    return conn.cursor().execute(query).fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Login OK. Bem-vindo, {resultado[1]}!")
    else:
        print("Usuario ou senha invalidos.")
