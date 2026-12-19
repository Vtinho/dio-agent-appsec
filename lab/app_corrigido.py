"""LABORATORIO: versao corrigida do app.py, com consulta parametrizada."""
import sqlite3


def criar_banco():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")
    return con


def login(con, nome, senha):
    # CORRIGIDO: os valores vao separados do comando SQL
    sql = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    return con.execute(sql, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()
    nome = input("Usuario: ")
    senha = input("Senha: ")
    print("Login OK" if login(con, nome, senha) else "Login negado")
