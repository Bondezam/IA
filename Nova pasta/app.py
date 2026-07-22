import tkinter as tk

def display():
    mostrar_texto = dado.get()
    mostrar.config(text= mostrar_texto)
    
janela = tk.Tk()
janela.geometry('500x500')

tk.Label(janela, text = 'CADASTRE O EMAIL: ').pack(pady=10)
dado= tk.Entry(janela)
dado.pack(pady=5)

btn = tk.Button(janela, text = 'ENVIAR', command= display)
btn.pack(pady=5)

mostrar = tk.Label(janela, text='')
mostrar.pack()

janela.mainloop()