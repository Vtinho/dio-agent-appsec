"""LABORATORIO: app PROPOSITALMENTE VULNERAVEL a SQL Injection.
Use apenas localmente, para estudo. Nunca publique este codigo como app real.
"""
import sqlite3


def criar_banco():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")
    return con


def login(con, nome, senha):
    # VULNERAVEL: monta o SQL juntando o que a pessoa digitou
    sql = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return con.execute(sql).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()
    nome = input("Usuario: ")
    senha = input("Senha: ")
    print("Login OK" if login(con, nome, senha) else "Login negado")
