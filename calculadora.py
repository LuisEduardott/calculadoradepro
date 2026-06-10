import tkinter as tk
from tkinter import messagebox

# Funções

def adicionar(valor):
    display.insert(tk.END, valor)

def limpar():
    display.delete(0, tk.END)

def calcular():
    try:
        expressao = display.get()
        expressao = expressao.replace("X", "*").replace("÷", "/")

        resultado = eval(expressao)

        display.delete(0, tk.END)
        display.insert(tk.END, str(resultado))

    except ZeroDivisionError:
        messagebox.showerror("Erro", "Divisão por zero")
        limpar()

    except:
        messagebox.showerror("Erro", "Expressão inválida")
        limpar()


# Janela

janela = tk.Tk()
janela.title("Calculadora Senai")
janela.geometry("336x500")
janela.resizable(False, False)
janela.configure(bg="white")

for i in range(4):
    janela.grid_columnconfigure(i, weight=1)

for i in range(6):
    janela.grid_rowconfigure(i, weight=1)

# Display

display = tk.Entry(
    janela,
    font=("Arial", 24),
    justify="right",
    bd=8,
    relief="sunken",
    bg="white",
    fg="black",
    insertbackground="black"
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=10,
    pady=10,
    ipady=10,
    sticky="nsew"
)

# Cores

cor_numero = "#ffffff"
cor_operador = "#ff9500"
cor_especial = "#d0d0d0"

# Layout

layout = [
    ["C", "±", "%", "÷"],
    ["7", "8", "9", "X"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

for row, linha in enumerate(layout, start=1):
    col = 0

    for botao in linha:

        if botao in ["+", "-", "X", "÷", "="]:
            cor = cor_operador
        elif botao in ["C", "±", "%"]:
            cor = cor_especial
        else:
            cor = cor_numero

        if botao == "=":
            comando = calcular
        elif botao == "C":
            comando = limpar
        else:
            comando = lambda v=botao: adicionar(v)

        btn = tk.Button(
            janela,
            text=botao,
            font=("Arial", 18, "bold"),
            bg=cor,
            fg="black",
            bd=1,
            relief="raised",
            command=comando
        )

        if botao == "0":
            btn.grid(
                row=row,
                column=col,
                columnspan=2,
                padx=3,
                pady=3,
                sticky="nsew"
            )
            col += 2
        else:
            btn.grid(
                row=row,
                column=col,
                padx=3,
                pady=3,
                sticky="nsew"
            )
            col += 1

janela.mainloop()