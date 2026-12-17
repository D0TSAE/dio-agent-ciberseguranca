"""
app_fixed.py - Versao CORRIGIDA do login de laboratorio.

Correcoes em relacao ao app.py:
1. Consulta parametrizada: a entrada do usuario nunca vira parte do SQL.
2. Senhas guardadas com hash (PBKDF2 + salt), nunca em texto puro.
3. Comparacao em tempo constante e sem log do SQL com dados digitados.

Como rodar:  python lab/app_fixed.py
"""
import hashlib
import hmac
import os
import sqlite3

ITERACOES = 200_000


def gerar_hash(senha, salt=None):
    salt = salt or os.urandom(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)
    return salt, h


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, salt BLOB, hash BLOB)")
    for usuario, senha in [("admin", "admin123"), ("maria", "senha@2024")]:
        salt, h = gerar_hash(senha)
        cur.execute("INSERT INTO usuarios (usuario, salt, hash) VALUES (?, ?, ?)", (usuario, salt, h))
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # CORRECAO: o "?" e preenchido pelo driver, como dado e nao como codigo SQL
    linha = conn.cursor().execute(
        "SELECT id, usuario, salt, hash FROM usuarios WHERE usuario = ?", (usuario,)
    ).fetchone()
    if not linha:
        return None
    _, h = gerar_hash(senha, linha[2])
    return linha if hmac.compare_digest(h, linha[3]) else None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Login OK. Bem-vindo, {resultado[1]}!")
    else:
        print("Usuario ou senha invalidos.")
