from conexao import conectar

def inserir_artigo(nome, categoria, preco):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        sql = 'INSERT INTO artigos(nome, categoria, preco) VALUES (%s, %s, %s)'
        valores = (nome, categoria, preco)
        cursor.execute(sql, valores)
        conexao.commit()
        cursor.close()
        conexao.close()