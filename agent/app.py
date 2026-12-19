import sqlite3


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado"

    try:
        conexao = sqlite3.connect("banco_de_dados.db")
        try:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            )
            resultado = cursor.fetchone()
        finally:
            conexao.close()
    except sqlite3.Error:
        return "Acesso Negado"

    return "Acesso Permitido" if resultado else "Acesso Negado"