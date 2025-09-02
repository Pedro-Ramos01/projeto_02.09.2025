import tkinter as tk
from tkinter import messagebox
from inserir_artigo import inserir_artigo

def cadastro_artigo():
    nome = entry_nome.get()
    categoria = entry_categoria.get()
    preco = entry_preco.get()

    if nome == '' or categoria == '' or preco == '' :
        messagebox.showwarning('Atenção, preencha todos os campos!!')
        return
    try:
        inserir_artigo(nome, categoria, preco)
        messagebox.showinfo('','Produto cadastrado com sucesso')
        entry_nome.delete(0, tk.END)
        entry_categoria.delete(0, tk.END)
        entry_preco.delete(0, tk.END)
        entry_nome.focus_set()
    except Exception as e:
        messagebox.showerror(f'Erro, não foi possivel cadastrar: {e}')

# Janela
janela = tk.Tk()
janela.title('Cadastro de Produtos')
janela.geometry('350x250')
janela.resizable(False, False)

# campos
tk.Label(janela, text='Nome:').pack(pady=5)
entry_nome = tk.Entry(janela, width=40)
entry_nome.pack()

tk.Label(janela, text='Categoria:').pack(pady=5)
entry_categoria = tk.Entry(janela, width=40)
entry_categoria.pack()

tk.Label(janela, text='Preço:').pack(pady=5)
entry_preco = tk.Entry(janela, width=40)
entry_preco.pack()

# Botão
btn_cadastrar = tk.Button(janela, text='CADASTRAR', command=cadastro_artigo)
btn_cadastrar.pack(pady=15)

# loop
janela.mainloop()