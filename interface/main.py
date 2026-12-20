import tkinter as tk
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from sistema import animais 
janela = tk.Tk()

janela.title("SGA - Sistema de Gerenciamento de Animais")
janela.geometry("1000x600")

frame_topo = tk.Frame(janela, bg="gray", height=80 )
frame_topo.pack(fill="x")

titulo = tk.Label(
frame_topo,
text="SGA - Sistema de Gestão de Animais",
font=("Arial", 18, "bold"),
bg="gray",
fg="white",
)
titulo.pack(pady=20)

frame_menu = tk.Frame(janela, bg="blue", width=200, height=520)
frame_menu.pack(side="left", fill="y")

entradas = []

def cadastrar_animais():
    limpar_tela()

    campos = ("Brinco", "Nome", "Raça", "Idade", "Peso")

    for campo in campos:
        label = tk.Label(
            frame_principal,
            text=campo,
            font=("Arial", 12),
            bg="white",
            fg="black"
        )
        label.pack(pady=5)

        entrada = tk.Entry(frame_principal)
        entradas.append(entrada)
        entrada.pack(pady=5)

    btn_cadastrar = tk.Button(
        frame_principal,
        text="Cadastrar animal",
        command=obter_dados
    )
    btn_cadastrar.pack(pady=20)

def obter_dados():        
    dados = [entrada.get() for entrada in entradas]
    
    dados[0] = int(dados[0])

    print(type(dados[0]))
    
    resultado = animais.cadastrar_animal(*dados)

    print(resultado)

def listar_animais():
        limpar_tela()
        listar_animais = tk.Label(
        frame_principal,
        text="Lista de Animais!",
        font=("Arial", 12),
        bg="white",
        fg="black"
    )
        listar_animais.pack(pady=20)

        lista = animais.listar_animais()
        for animal in lista:
            lbl_item = tk.Label(
                frame_principal, 
                text=str(animal), # Converte os dados do animal para texto
                font=("Arial", 12), 
                bg="white", 
                fg="black"
            )
            lbl_item.pack(pady=2)

    

def consultar_animais():
    limpar_tela()
    consultar_animais = tk.Label(
        frame_principal,
        text="Consultar animais!",
        font=("Arial", 12),
        bg="white",
        fg="black"
    )
    consultar_animais.pack(pady=20)
    
def limpar_tela():
    for widget in frame_principal.winfo_children():
        widget.destroy()

btn_cadastrar = tk.Button(
    frame_menu,
    text="Cadastrar Animal",
    font=("Arial", 12),
    width=20,
    height=2,
    bg="#88E788",
    fg="black",
    command= cadastrar_animais
)

btn_cadastrar.pack(pady=10)

btn_lista_animais = tk.Button(
    frame_menu,
    text="Ver lista de animais",
    font=("Arial", 12),
    width=20,
    height=2,
    bg="#88E788",
    fg="black",
    command=listar_animais
)
btn_lista_animais.pack(pady=10)

btn_consulta = tk.Button(
    frame_menu,
    text="Consultar animal",
    font=("Arial", 12),
    width=20,
    height=2,
    bg="#88E788",
    fg="black",
    command=consultar_animais
)
btn_consulta.pack(pady=10)

frame_principal = tk.Frame(janela, bg="white", width=800, height=520)
frame_principal.pack(side="right", fill="both", expand=True)



janela.mainloop()
