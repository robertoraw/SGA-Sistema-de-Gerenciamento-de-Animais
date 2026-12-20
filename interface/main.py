import math
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

# Permite importar a pasta "sistema" estando ao lado deste arquivo ou na pasta acima dele.
PASTA = os.path.dirname(os.path.abspath(__file__))
sys.path.append(PASTA)
sys.path.append(os.path.dirname(PASTA))

from sistema import animais

# ------------------------------------------------------------------ aparência
# Paleta: verdes de lavoura, lima de broto novo e um vermelho terra para ações de risco.
VERDE_FOLHA = "#123524"        # menu lateral e faixas escuras
VERDE_MENU_HOVER = "#1D4A34"   # menu ao passar o mouse
VERDE_MATA = "#1F6B43"         # botões principais
VERDE_MATA_HOVER = "#17553A"
LIMA = "#B8E04A"               # destaque (item ativo, detalhes)
FUNDO = "#EEF2EA"             # fundo da área de trabalho
CARTAO = "#FFFFFF"
BORDA = "#D5DECE"
CAMPO = "#F6F9F3"
TEXTO = "#1C2A21"
TEXTO_SUAVE = "#66776B"
TEXTO_CLARO = "#A9C7B3"        # texto sobre fundo escuro
TERRA = "#A8452F"              # remover
TERRA_HOVER = "#8C3624"

FONTE = ("Segoe UI", 11)
FONTE_ROTULO = ("Segoe UI", 10)
FONTE_BOTAO = ("Segoe UI", 11, "bold")
FONTE_TITULO = ("Georgia", 22, "bold")

entradas = []
itens_menu = {}


class BotaoArredondado(tk.Canvas):
    """Botão com cantos arredondados, efeito ao passar o mouse e ícone opcional."""

    def __init__(self, pai, texto, comando, largura=200, altura=44,
                 cor=VERDE_MATA, cor_hover=VERDE_MATA_HOVER, cor_texto="white",
                 fundo=CARTAO, fonte=FONTE_BOTAO, raio=14, esquerda=False, icone=None):
        super().__init__(pai, width=largura, height=altura, bg=fundo,
                         highlightthickness=0, bd=0, cursor="hand2")
        self.comando = comando
        self.largura = largura
        self.altura = altura
        self.cor = cor
        self.cor_hover = cor_hover
        self.cor_texto = cor_texto
        self._linhas = []
        self._circulos = []

        r = raio
        pontos = [r, 0, largura - r, 0, largura, 0, largura, r,
                  largura, altura - r, largura, altura, largura - r, altura,
                  r, altura, 0, altura, 0, altura - r, 0, r, 0, 0]
        self.forma = self.create_polygon(pontos, smooth=True, fill=cor, outline=cor)

        if icone:
            self._desenhar_icone(icone)

        if esquerda:
            x_texto = 52 if icone else 20
            self.texto = self.create_text(x_texto, altura / 2, text=texto,
                                          fill=cor_texto, font=fonte, anchor="w")
        else:
            self.texto = self.create_text(largura / 2, altura / 2, text=texto,
                                          fill=cor_texto, font=fonte)

        self.bind("<Enter>", lambda e: self.itemconfig(self.forma, fill=self.cor_hover, outline=self.cor_hover))
        self.bind("<Leave>", lambda e: self.itemconfig(self.forma, fill=self.cor, outline=self.cor))
        self.bind("<ButtonRelease-1>", self._soltar)

    def _desenhar_icone(self, icone):
        cx, cy = 26, self.altura / 2
        if icone == "mais":
            self._linhas.append(self.create_line(cx - 7, cy, cx + 7, cy, width=2, capstyle="round"))
            self._linhas.append(self.create_line(cx, cy - 7, cx, cy + 7, width=2, capstyle="round"))
        elif icone == "lista":
            for deslocamento in (-6, 0, 6):
                self._linhas.append(self.create_line(cx - 8, cy + deslocamento, cx + 8, cy + deslocamento,
                                                     width=2, capstyle="round"))
        elif icone == "lupa":
            self._circulos.append(self.create_oval(cx - 8, cy - 8, cx + 3, cy + 3, width=2, fill=""))
            self._linhas.append(self.create_line(cx + 3, cy + 3, cx + 8, cy + 8, width=2, capstyle="round"))
        self._pintar_icone()

    def _pintar_icone(self):
        for item in self._linhas:
            self.itemconfig(item, fill=self.cor_texto)
        for item in self._circulos:
            self.itemconfig(item, outline=self.cor_texto)

    def configurar_cores(self, cor, cor_hover, cor_texto):
        self.cor, self.cor_hover, self.cor_texto = cor, cor_hover, cor_texto
        self.itemconfig(self.forma, fill=cor, outline=cor)
        self.itemconfig(self.texto, fill=cor_texto)
        self._pintar_icone()

    def _soltar(self, evento):
        if 0 <= evento.x <= self.largura and 0 <= evento.y <= self.altura:
            self.comando()


def configurar_estilos():
    estilo = ttk.Style()
    estilo.theme_use("clam")

    estilo.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
    estilo.configure(
        "Treeview",
        background=CARTAO,
        fieldbackground=CARTAO,
        foreground=TEXTO,
        rowheight=38,
        font=FONTE,
        borderwidth=0,
    )
    estilo.map(
        "Treeview",
        background=[("selected", "#CDE7A8")],
        foreground=[("selected", VERDE_FOLHA)],
    )
    estilo.configure(
        "Treeview.Heading",
        background=VERDE_FOLHA,
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padding=(10, 11),
    )
    estilo.map("Treeview.Heading", background=[("active", VERDE_MENU_HOVER)])

    estilo.layout(
        "Vertical.TScrollbar",
        [("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [
            ("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})],
    )
    estilo.configure(
        "Vertical.TScrollbar",
        width=12,
        background="#B7C9AE",
        troughcolor=FUNDO,
        bordercolor=FUNDO,
        lightcolor="#B7C9AE",
        darkcolor="#B7C9AE",
        arrowcolor=VERDE_FOLHA,
        relief="flat",
    )


# ---------------------------------------------------------------- utilitários

def limpar_widgets(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def limpar_tela():
    entradas.clear()  # evita guardar campos que já foram destruídos
    limpar_widgets(frame_principal)


def definir_menu_ativo(nome):
    """Destaca no menu a tela que está aberta."""
    for chave, botao in itens_menu.items():
        if chave == nome:
            botao.configurar_cores(LIMA, LIMA, VERDE_FOLHA)
        else:
            botao.configurar_cores(VERDE_FOLHA, VERDE_MENU_HOVER, "#DCEBDD")


def titulo_tela(texto, subtitulo=""):
    cabecalho = tk.Frame(frame_principal, bg=FUNDO)
    cabecalho.pack(fill="x", padx=32, pady=(28, 18))

    tk.Label(cabecalho, text=texto, font=FONTE_TITULO, bg=FUNDO, fg=VERDE_FOLHA).pack(anchor="w")
    if subtitulo:
        tk.Label(cabecalho, text=subtitulo, font=FONTE, bg=FUNDO, fg=TEXTO_SUAVE).pack(anchor="w", pady=(4, 0))


def criar_cartao(pai):
    return tk.Frame(pai, bg=CARTAO, highlightthickness=1,
                    highlightbackground=BORDA, highlightcolor=BORDA)


def criar_campo(pai, rotulo):
    """Devolve (quadro, entrada): o quadro com rótulo + campo, e o campo para leitura."""
    quadro = tk.Frame(pai, bg=CARTAO)
    tk.Label(quadro, text=rotulo, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w")
    entrada = tk.Entry(
        quadro,
        font=FONTE,
        bg=CAMPO,
        fg=TEXTO,
        relief="flat",
        highlightthickness=1,
        highlightbackground=BORDA,
        highlightcolor=VERDE_MATA,
        insertbackground=TEXTO,
    )
    entrada.pack(fill="x", ipady=8, pady=(4, 0))
    return quadro, entrada


def remover_com_confirmacao(brinco):
    """Pede confirmação e remove o animal. Devolve True se removeu."""
    animal = animais.consultar_animal(brinco)
    if animal is None:
        messagebox.showwarning("Atenção", f"Nenhum animal com o brinco {brinco}.")
        return False

    confirmou = messagebox.askyesno(
        "Confirmar remoção",
        f"Remover o animal {animal['Nome']} (brinco {brinco})?\n\nEsta ação não pode ser desfeita.",
    )
    if not confirmou:
        return False

    try:
        animais.remover_animal(brinco)
    except OSError as erro:
        messagebox.showerror("Erro", f"Não foi possível salvar a remoção:\n{erro}")
        return False

    messagebox.showinfo("Removido", "Animal removido com sucesso.")
    return True


# ---------------------------------------------------------------- boas-vindas

def mostrar_boas_vindas():
    limpar_tela()
    definir_menu_ativo(None)

    faixa = tk.Frame(frame_principal, bg=VERDE_FOLHA, height=210)
    faixa.pack(fill="x", padx=32, pady=(32, 20))
    faixa.pack_propagate(False)

    # Ilustração: fileiras de plantio em perspectiva e um sol de lima.
    campo = tk.Canvas(faixa, width=460, height=210, bg=VERDE_FOLHA, highlightthickness=0)
    campo.place(relx=1.0, rely=0, anchor="ne")
    campo.create_oval(300, 22, 356, 78, fill=LIMA, outline="")
    campo.create_polygon(300, 92, 40, 210, 700, 210, fill="#1A4A33", outline="")
    for indice, x_base in enumerate(range(40, 720, 52)):
        cor = "#2A6B49" if indice % 2 == 0 else "#215A3E"
        campo.create_line(300, 92, x_base, 210, fill=cor, width=6)

    texto = tk.Frame(faixa, bg=VERDE_FOLHA)
    texto.place(x=36, rely=0.5, anchor="w")
    tk.Label(texto, text="Bem-vindo ao SGA", font=("Georgia", 28, "bold"),
             bg=VERDE_FOLHA, fg="white").pack(anchor="w")
    tk.Label(texto, text="Cadastre, consulte e acompanhe os animais\ndo seu rebanho em um só lugar.",
             font=("Segoe UI", 12), bg=VERDE_FOLHA, fg=TEXTO_CLARO, justify="left").pack(anchor="w", pady=(8, 0))

    linha = tk.Frame(frame_principal, bg=FUNDO)
    linha.pack(fill="x", padx=32)
    linha.columnconfigure(0, weight=1, uniform="cartoes")
    linha.columnconfigure(1, weight=2, uniform="cartoes")

    total = len(animais.listar_animais())

    cartao_total = criar_cartao(linha)
    cartao_total.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
    tk.Label(cartao_total, text="Animais cadastrados", font=FONTE_ROTULO,
             bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w", padx=22, pady=(20, 0))
    tk.Label(cartao_total, text=str(total), font=("Georgia", 38, "bold"),
             bg=CARTAO, fg=VERDE_MATA).pack(anchor="w", padx=22, pady=(0, 18))

    cartao_inicio = criar_cartao(linha)
    cartao_inicio.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
    tk.Label(cartao_inicio, text="Por onde começar", font=("Segoe UI", 11, "bold"),
             bg=CARTAO, fg=TEXTO).pack(anchor="w", padx=22, pady=(20, 6))
    for nome, descricao in (
        ("Cadastrar Animal", "registre um novo animal pelo número do brinco."),
        ("Ver lista de animais", "veja todo o rebanho em uma tabela."),
        ("Consultar animal", "busque os dados de um animal pelo brinco."),
    ):
        item = tk.Frame(cartao_inicio, bg=CARTAO)
        item.pack(anchor="w", padx=22, pady=2)
        tk.Label(item, text=nome, font=("Segoe UI", 10, "bold"), bg=CARTAO, fg=VERDE_MATA).pack(side="left")
        tk.Label(item, text="  " + descricao, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE).pack(side="left")
    tk.Frame(cartao_inicio, bg=CARTAO, height=14).pack()


# -------------------------------------------------------------------- cadastro

def cadastrar_animais():
    limpar_tela()
    definir_menu_ativo("cadastrar")
    titulo_tela("Cadastrar animal", "Preencha os dados para registrar um novo animal no rebanho.")

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="x", padx=32)

    formulario = tk.Frame(cartao, bg=CARTAO)
    formulario.pack(fill="x", padx=18, pady=(18, 6))
    formulario.columnconfigure(0, weight=1, uniform="colunas")
    formulario.columnconfigure(1, weight=1, uniform="colunas")

    for indice, campo in enumerate(("Brinco", "Nome", "Raça", "Idade (anos)", "Peso (kg)")):
        quadro, entrada = criar_campo(formulario, campo)
        quadro.grid(row=indice // 2, column=indice % 2, sticky="ew", padx=10, pady=9)
        entradas.append(entrada)

    entradas[0].focus_set()
    entradas[-1].bind("<Return>", lambda evento: obter_dados())

    rodape = tk.Frame(cartao, bg=CARTAO)
    rodape.pack(fill="x", padx=18, pady=(8, 22))
    BotaoArredondado(rodape, "Cadastrar animal", obter_dados, largura=200, fundo=CARTAO).pack(side="right", padx=10)


def obter_dados():
    brinco, nome, raca, idade, peso = [e.get().strip() for e in entradas]

    if not all((brinco, nome, raca, idade, peso)):
        messagebox.showwarning("Atenção", "Preencha todos os campos.")
        return

    try:
        brinco = int(brinco)
        idade = int(idade)
        peso = float(peso.replace(",", "."))
    except ValueError:
        messagebox.showerror(
            "Erro",
            "Brinco e idade devem ser números inteiros e o peso deve ser um número.",
        )
        return

    if brinco <= 0 or idade < 0 or peso <= 0 or not math.isfinite(peso):
        messagebox.showerror(
            "Erro",
            "O brinco e o peso devem ser maiores que zero e a idade não pode ser negativa.",
        )
        return

    try:
        cadastrou = animais.cadastrar_animal(brinco, nome, raca, idade, peso)
    except OSError as erro:
        messagebox.showerror("Erro", f"Não foi possível salvar o cadastro:\n{erro}")
        return

    if cadastrou:
        messagebox.showinfo("Sucesso", "Animal cadastrado com sucesso!")
        for entrada in entradas:
            entrada.delete(0, tk.END)
        entradas[0].focus_set()
    else:
        messagebox.showwarning("Atenção", f"Já existe um animal com o brinco {brinco}.")


# ----------------------------------------------------------------------- lista

def listar_animais():
    limpar_tela()
    definir_menu_ativo("lista")

    lista = animais.listar_animais()
    quantidade = len(lista)

    if not lista:
        titulo_tela("Lista de animais", "Todos os animais do rebanho aparecem aqui.")
        cartao = criar_cartao(frame_principal)
        cartao.pack(fill="x", padx=32)
        tk.Label(cartao, text="Nenhum animal cadastrado ainda.", font=("Segoe UI", 12, "bold"),
                 bg=CARTAO, fg=TEXTO).pack(anchor="w", padx=24, pady=(24, 2))
        tk.Label(cartao, text="Use Cadastrar Animal no menu para registrar o primeiro.", font=FONTE,
                 bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w", padx=24, pady=(0, 24))
        return

    resumo = "1 animal cadastrado" if quantidade == 1 else f"{quantidade} animais cadastrados"
    titulo_tela("Lista de animais", f"{resumo}. Selecione uma linha para removê-la.")

    colunas = ("Brinco", "Nome", "Raça", "Idade", "Peso")
    titulos = {"Brinco": "Brinco", "Nome": "Nome", "Raça": "Raça", "Idade": "Idade (anos)", "Peso": "Peso (kg)"}

    rodape = tk.Frame(frame_principal, bg=FUNDO)
    rodape.pack(side="bottom", fill="x", padx=32, pady=(0, 24))
    BotaoArredondado(
        rodape,
        "Remover selecionado",
        lambda: remover_selecionado(tabela),
        largura=220,
        cor=TERRA,
        cor_hover=TERRA_HOVER,
        fundo=FUNDO,
    ).pack(side="right")

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="both", expand=True, padx=32, pady=(0, 16))

    tabela = ttk.Treeview(cartao, columns=colunas, show="headings", selectmode="browse")
    for coluna in colunas:
        centralizado = coluna in ("Brinco", "Idade", "Peso")
        tabela.heading(coluna, text=titulos[coluna], anchor="center" if centralizado else "w")
        tabela.column(coluna, anchor="center" if centralizado else "w", width=120)

    barra = ttk.Scrollbar(cartao, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=barra.set)
    tabela.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")

    tabela.tag_configure("par", background="#F3F7EF")
    for posicao, animal in enumerate(lista):
        tabela.insert(
            "",
            "end",
            iid=str(animal["Brinco"]),
            values=[animal.get(coluna, "") for coluna in colunas],
            tags=("par",) if posicao % 2 else (),
        )


def remover_selecionado(tabela):
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showinfo("Atenção", "Selecione um animal na lista primeiro.")
        return

    if remover_com_confirmacao(int(selecionado[0])):
        listar_animais()  # atualiza a tabela


# -------------------------------------------------------------------- consulta

def consultar_animais():
    limpar_tela()
    definir_menu_ativo("consultar")
    titulo_tela("Consultar animal", "Digite o número do brinco para ver os dados do animal.")

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="x", padx=32)

    linha = tk.Frame(cartao, bg=CARTAO)
    linha.pack(fill="x", padx=18, pady=20)

    quadro, entrada = criar_campo(linha, "Brinco")
    quadro.pack(side="left", fill="x", expand=True, padx=10)
    entrada.focus_set()

    area_resultado = tk.Frame(frame_principal, bg=FUNDO)

    def buscar():
        limpar_widgets(area_resultado)

        try:
            brinco = int(entrada.get().strip())
        except ValueError:
            messagebox.showerror("Erro", "Digite um número de brinco válido.")
            return

        animal = animais.consultar_animal(brinco)
        if animal is None:
            messagebox.showinfo("Não encontrado", f"Nenhum animal com o brinco {brinco}.")
            return

        resultado = criar_cartao(area_resultado)
        resultado.pack(fill="x")

        faixa = tk.Frame(resultado, bg=VERDE_FOLHA)
        faixa.pack(fill="x")
        tk.Label(faixa, text=str(animal.get("Nome", "")), font=("Georgia", 18, "bold"),
                 bg=VERDE_FOLHA, fg="white").pack(side="left", padx=24, pady=16)

        dados = tk.Frame(resultado, bg=CARTAO)
        dados.pack(fill="x", padx=14, pady=(18, 4))
        rotulos = {"Idade": "Idade (anos)", "Peso": "Peso (kg)"}
        campos = [(c, v) for c, v in animal.items() if c != "Nome"]
        for coluna_grade, (campo, valor) in enumerate(campos):
            dados.columnconfigure(coluna_grade, weight=1, uniform="dados")
            bloco = tk.Frame(dados, bg=CARTAO)
            bloco.grid(row=0, column=coluna_grade, sticky="w", padx=10, pady=6)
            tk.Label(bloco, text=rotulos.get(campo, campo), font=FONTE_ROTULO,
                     bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w")
            tk.Label(bloco, text=str(valor), font=("Segoe UI", 15, "bold"),
                     bg=CARTAO, fg=TEXTO).pack(anchor="w")

        def remover_este():
            if remover_com_confirmacao(brinco):
                limpar_widgets(area_resultado)
                entrada.delete(0, tk.END)

        rodape = tk.Frame(resultado, bg=CARTAO)
        rodape.pack(fill="x", padx=14, pady=(8, 20))
        BotaoArredondado(rodape, "Remover este animal", remover_este, largura=210,
                         cor=TERRA, cor_hover=TERRA_HOVER, fundo=CARTAO).pack(side="right", padx=10)

    entrada.bind("<Return>", lambda evento: buscar())
    BotaoArredondado(linha, "Buscar", buscar, largura=130, fundo=CARTAO).pack(side="right", anchor="s", padx=10)
    area_resultado.pack(fill="x", padx=32, pady=20)


# ------------------------------------------------------------------ janela

janela = tk.Tk()
janela.title("SGA - Sistema de Gerenciamento de Animais")
janela.configure(bg=FUNDO)

largura_janela, altura_janela = 1100, 680
x = max((janela.winfo_screenwidth() - largura_janela) // 2, 0)
y = max((janela.winfo_screenheight() - altura_janela) // 2 - 20, 0)
janela.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")
janela.minsize(980, 620)

configurar_estilos()

# Menu lateral
frame_menu = tk.Frame(janela, bg=VERDE_FOLHA, width=250)
frame_menu.pack(side="left", fill="y")
frame_menu.pack_propagate(False)

marca = tk.Frame(frame_menu, bg=VERDE_FOLHA)
marca.pack(fill="x", padx=22, pady=(28, 24))

logo = tk.Canvas(marca, width=44, height=44, bg=VERDE_FOLHA, highlightthickness=0)
logo.pack(side="left")
logo.create_oval(1, 1, 43, 43, fill=LIMA, outline="")
logo.create_polygon(12, 32, 12, 17, 22, 9, 33, 9, 32, 20, 24, 31, smooth=True, fill=VERDE_FOLHA, outline="")
logo.create_line(12, 33, 22, 22, fill=LIMA, width=2, capstyle="round")

nome_marca = tk.Frame(marca, bg=VERDE_FOLHA)
nome_marca.pack(side="left", padx=(12, 0))
tk.Label(nome_marca, text="SGA", font=("Georgia", 22, "bold"), bg=VERDE_FOLHA, fg="white").pack(anchor="w")
tk.Label(nome_marca, text="Gestão de animais", font=("Segoe UI", 9), bg=VERDE_FOLHA, fg=TEXTO_CLARO).pack(anchor="w")

tk.Frame(frame_menu, bg="#2B5A43", height=1).pack(fill="x", padx=22, pady=(0, 18))

for chave, texto_botao, icone, comando in (
    ("cadastrar", "Cadastrar Animal", "mais", cadastrar_animais),
    ("lista", "Ver lista de animais", "lista", listar_animais),
    ("consultar", "Consultar animal", "lupa", consultar_animais),
):
    botao = BotaoArredondado(
        frame_menu,
        texto_botao,
        comando,
        largura=218,
        altura=46,
        cor=VERDE_FOLHA,
        cor_hover=VERDE_MENU_HOVER,
        cor_texto="#DCEBDD",
        fundo=VERDE_FOLHA,
        fonte=FONTE,
        esquerda=True,
        icone=icone,
    )
    botao.pack(padx=16, pady=4)
    itens_menu[chave] = botao

tk.Label(frame_menu, text="Sistema de Gerenciamento\nde Animais", font=("Segoe UI", 9),
         bg=VERDE_FOLHA, fg="#6F9380", justify="left").pack(side="bottom", anchor="w", padx=24, pady=22)

# Área de trabalho
frame_principal = tk.Frame(janela, bg=FUNDO)
frame_principal.pack(side="right", fill="both", expand=True)

mostrar_boas_vindas()

# Se o animais.json estava corrompido, avisa o usuário assim que a janela abrir.
if animais.aviso_carregamento:
    janela.after(200, lambda: messagebox.showwarning("Atenção", animais.aviso_carregamento))

janela.mainloop()
