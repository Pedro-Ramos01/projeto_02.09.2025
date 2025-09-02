import mysql.connector as mc

def conectar():
    try:
        conexao = mc.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'esporte_db'
        )
        return conexao
    
    except mc.Error as erro:
        print(f'Erro na conexão: {erro}')
        return None