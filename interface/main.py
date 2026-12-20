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
CARTAO_HOVER = "#F3F8EE"
BORDA = "#D5DECE"
CAMPO = "#F6F9F3"
TEXTO = "#1C2A21"
TEXTO_SUAVE = "#66776B"
TEXTO_CLARO = "#A9C7B3"        # texto sobre fundo escuro
TERRA = "#A8452F"              # remover
TERRA_HOVER = "#8C3624"
SECUNDARIO = "#E0E9D8"         # botão secundário (Voltar)
SECUNDARIO_HOVER = "#CFDBC4"

FONTE = ("Segoe UI", 11)
FONTE_ROTULO = ("Segoe UI", 10)
FONTE_BOTAO = ("Segoe UI", 11, "bold")
FONTE_TITULO = ("Georgia", 22, "bold")

TODAS = "Todas as espécies"

# Largura das colunas da tabela (as que não estão aqui usam 110).
LARGURAS = {
    "Espécie": 170, "Identificação": 170, "Microchip": 170, "Anilha": 150,
    "Espécie da ave": 150, "Espécie do animal": 150, "Nome": 150, "Raça": 140,
    "Origem": 230, "Tipo de ave": 120, "Finalidade": 120, "CTF": 110, "Pelagem": 130,
    "Idade": 125, "Peso": 100, "Sexo": 100,
}

entradas = {}          # campos do formulário aberto: {chave: widget}
itens_menu = {}
especie_atual = None   # espécie do formulário aberto
tela_rolavel = None    # área com barra de rolagem da tela aberta, se houver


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

    # Listas de escolha (Combobox) com o mesmo visual dos campos de texto.
    estilo.configure(
        "TCombobox",
        fieldbackground=CAMPO,
        background=CAMPO,
        foreground=TEXTO,
        bordercolor=BORDA,
        lightcolor=BORDA,
        darkcolor=BORDA,
        arrowcolor=VERDE_FOLHA,
        padding=6,
        relief="flat",
    )
    estilo.map(
        "TCombobox",
        fieldbackground=[("readonly", CAMPO)],
        selectbackground=[("readonly", CAMPO)],
        selectforeground=[("readonly", TEXTO)],
        bordercolor=[("focus", VERDE_MATA)],
        lightcolor=[("focus", VERDE_MATA)],
        darkcolor=[("focus", VERDE_MATA)],
    )
    janela.option_add("*TCombobox*Listbox.font", FONTE)
    janela.option_add("*TCombobox*Listbox.background", CARTAO)
    janela.option_add("*TCombobox*Listbox.foreground", TEXTO)
    janela.option_add("*TCombobox*Listbox.selectBackground", "#CDE7A8")
    janela.option_add("*TCombobox*Listbox.selectForeground", VERDE_FOLHA)


# ---------------------------------------------------------------- utilitários

def limpar_widgets(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def limpar_tela():
    global tela_rolavel
    entradas.clear()  # evita guardar campos que já foram destruídos
    tela_rolavel = None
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


def criar_botao_voltar(pai, comando):
    return BotaoArredondado(pai, "Voltar", comando, largura=120, cor=SECUNDARIO,
                            cor_hover=SECUNDARIO_HOVER, cor_texto=VERDE_FOLHA, fundo=FUNDO)


def rolar_com_mouse(evento):
    """Roda do mouse na área com barra de rolagem da tela aberta."""
    tela = tela_rolavel
    if tela is None or not tela.winfo_exists():
        return
    conteudo = tela.bbox("all")
    if conteudo is None or conteudo[3] <= tela.winfo_height():
        return  # tudo cabe na tela, nada para rolar
    if getattr(evento, "num", None) == 4:
        passo = -1
    elif getattr(evento, "num", None) == 5:
        passo = 1
    else:
        passo = -1 if evento.delta > 0 else 1
    tela.yview_scroll(passo * 3, "units")


def criar_area_rolavel(pai):
    """Devolve (quadro, interno): coloque o quadro na tela e os campos dentro de interno."""
    global tela_rolavel
    quadro = tk.Frame(pai, bg=CARTAO)
    tela = tk.Canvas(quadro, bg=CARTAO, highlightthickness=0, bd=0, yscrollincrement=20)
    barra = ttk.Scrollbar(quadro, orient="vertical", command=tela.yview)
    interno = tk.Frame(tela, bg=CARTAO)
    janela_interna = tela.create_window((0, 0), window=interno, anchor="nw")

    tela.configure(yscrollcommand=barra.set)
    interno.bind("<Configure>", lambda e: tela.configure(scrollregion=tela.bbox("all")))
    tela.bind("<Configure>", lambda e: tela.itemconfigure(janela_interna, width=e.width))

    tela.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    tela_rolavel = tela
    return quadro, interno


def criar_campo(pai, rotulo, tipo="texto", obrigatorio=True):
    """Devolve (quadro, widget): rótulo + campo de texto ou lista de escolha."""
    texto_rotulo = rotulo
    if tipo == "data":
        texto_rotulo += " (dd/mm/aaaa)"
    if obrigatorio:
        texto_rotulo += " *"  # campos com * são obrigatórios

    quadro = tk.Frame(pai, bg=CARTAO)
    tk.Label(quadro, text=texto_rotulo, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE,
             anchor="w").pack(fill="x")

    if tipo.startswith("escolha:"):
        widget = ttk.Combobox(quadro, values=tipo.split(":", 1)[1].split("|"), state="readonly", font=FONTE)
        widget.pack(fill="x", ipady=5, pady=(4, 0))
        # Evita que a roda do mouse troque a opção sem querer ao rolar o formulário.
        widget.bind("<MouseWheel>", lambda e: (rolar_com_mouse(e), "break")[1])
    else:
        widget = tk.Entry(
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
        widget.pack(fill="x", ipady=8, pady=(4, 0))
    return quadro, widget


def limpar_campo(widget):
    if isinstance(widget, ttk.Combobox):
        widget.set("")
    else:
        widget.delete(0, tk.END)


def criar_cartao_clicavel(pai, titulo, resumo, comando):
    """Cartão que muda de cor ao passar o mouse e executa o comando ao ser clicado."""
    cartao = tk.Frame(pai, bg=CARTAO, highlightthickness=1,
                      highlightbackground=BORDA, highlightcolor=BORDA, cursor="hand2")
    faixa = tk.Frame(cartao, bg=VERDE_MATA, height=4)
    faixa.pack(fill="x")
    rotulo_titulo = tk.Label(cartao, text=titulo, font=("Georgia", 15, "bold"), bg=CARTAO,
                             fg=VERDE_FOLHA, anchor="w", cursor="hand2")
    rotulo_titulo.pack(fill="x", padx=18, pady=(14, 2))
    rotulo_resumo = tk.Label(cartao, text=resumo, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE,
                             anchor="w", justify="left", wraplength=210, cursor="hand2")
    rotulo_resumo.pack(fill="x", padx=18, pady=(0, 18))

    partes = (cartao, faixa, rotulo_titulo, rotulo_resumo)

    def pintar(cor):
        for parte in (cartao, rotulo_titulo, rotulo_resumo):
            parte.configure(bg=cor)

    def ao_sair(evento):
        x, y = cartao.winfo_pointerxy()
        if cartao.winfo_containing(x, y) not in partes:
            pintar(CARTAO)

    for parte in partes:
        parte.bind("<Enter>", lambda e: pintar(CARTAO_HOVER))
        parte.bind("<Leave>", ao_sair)
        parte.bind("<ButtonRelease-1>", lambda e: comando())
    return cartao


def remover_com_confirmacao(especie, identificacao):
    """Pede confirmação e remove o animal. Devolve True se removeu."""
    animal = animais.consultar_animal(especie, identificacao)
    if animal is None:
        messagebox.showwarning("Atenção", f"Animal não encontrado: {identificacao}.")
        return False

    nome = animal.get("Nome") or f"{animais.rotulo_identificacao(especie)} {identificacao}"
    confirmou = messagebox.askyesno(
        "Confirmar remoção",
        f"Remover {nome} ({especie})?\n\nEsta ação não pode ser desfeita.",
    )
    if not confirmou:
        return False

    try:
        animais.remover_animal(especie, identificacao)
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
        ("Cadastrar Animal", "escolha a espécie e registre com a identificação certa."),
        ("Ver lista de animais", "veja o rebanho em tabela e filtre por espécie."),
        ("Consultar animal", "busque um animal pela identificação."),
    ):
        item = tk.Frame(cartao_inicio, bg=CARTAO)
        item.pack(anchor="w", padx=22, pady=2)
        tk.Label(item, text=nome, font=("Segoe UI", 10, "bold"), bg=CARTAO, fg=VERDE_MATA).pack(side="left")
        tk.Label(item, text="  " + descricao, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE).pack(side="left")
    tk.Frame(cartao_inicio, bg=CARTAO, height=14).pack()


# -------------------------------------------------------------------- cadastro

def cadastrar_animais():
    """Primeira etapa: escolher a espécie."""
    limpar_tela()
    definir_menu_ativo("cadastrar")
    titulo_tela("Cadastrar animal", "Escolha a espécie. Cada uma usa a sua própria identificação.")

    grade = tk.Frame(frame_principal, bg=FUNDO)
    grade.pack(fill="x", padx=24)
    for coluna in range(3):
        grade.columnconfigure(coluna, weight=1, uniform="especies")

    for posicao, (grupo, info) in enumerate(animais.GRUPOS.items()):
        cartao = criar_cartao_clicavel(grade, grupo, info["resumo"], lambda g=grupo: escolher_grupo(g))
        cartao.grid(row=posicao // 3, column=posicao % 3, sticky="nsew", padx=8, pady=8)


def escolher_grupo(grupo):
    especies = animais.GRUPOS[grupo]["especies"]
    if len(especies) == 1:
        formulario_cadastro(especies[0])
    else:
        escolher_variante(grupo)


def escolher_variante(grupo):
    """Segunda etapa, só para grupos com mais de um tipo (ex.: aves)."""
    limpar_tela()
    definir_menu_ativo("cadastrar")
    titulo_tela(grupo, "Escolha como esses animais são identificados.")

    grade = tk.Frame(frame_principal, bg=FUNDO)
    grade.pack(fill="x", padx=24)

    especies = animais.GRUPOS[grupo]["especies"]
    for coluna, especie in enumerate(especies):
        grade.columnconfigure(coluna, weight=1, uniform="variantes")
        config = animais.ESPECIES[especie]
        descricao = f"{config['resumo']}.\n{config.get('detalhe', '')}".strip()
        cartao = criar_cartao_clicavel(grade, config["titulo"], descricao,
                                       lambda e=especie: formulario_cadastro(e))
        cartao.grid(row=0, column=coluna, sticky="nsew", padx=8, pady=8)

    rodape = tk.Frame(frame_principal, bg=FUNDO)
    rodape.pack(side="bottom", fill="x", padx=32, pady=(0, 24))
    criar_botao_voltar(rodape, cadastrar_animais).pack(side="left")


def grupo_da_especie(especie):
    for grupo, info in animais.GRUPOS.items():
        if especie in info["especies"]:
            return grupo
    return None


def voltar_cadastro():
    grupo = grupo_da_especie(especie_atual)
    if grupo and len(animais.GRUPOS[grupo]["especies"]) > 1:
        escolher_variante(grupo)
    else:
        cadastrar_animais()


def formulario_cadastro(especie):
    """Terceira etapa: formulário com os campos da espécie escolhida."""
    global especie_atual
    limpar_tela()
    definir_menu_ativo("cadastrar")
    especie_atual = especie
    config = animais.ESPECIES[especie]

    titulo_tela(f"Cadastrar: {config['titulo']}", f"Identificação: {config['resumo']}. Campos com * são obrigatórios.")

    rodape = tk.Frame(frame_principal, bg=FUNDO)
    rodape.pack(side="bottom", fill="x", padx=32, pady=(0, 24))
    BotaoArredondado(rodape, "Cadastrar animal", obter_dados, largura=200, fundo=FUNDO).pack(side="right")
    criar_botao_voltar(rodape, voltar_cadastro).pack(side="right", padx=(0, 12))

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="both", expand=True, padx=32, pady=(0, 16))
    quadro, interno = criar_area_rolavel(cartao)
    quadro.pack(fill="both", expand=True, padx=8, pady=8)

    campos = config["campos"]
    colunas = 3 if len(campos) > 8 else 2
    for coluna in range(colunas):
        interno.columnconfigure(coluna, weight=1, uniform="colunas")

    for posicao, campo in enumerate(campos):
        quadro_campo, widget = criar_campo(interno, campo.rotulo, campo.tipo, campo.obrigatorio)
        quadro_campo.grid(row=posicao // colunas, column=posicao % colunas, sticky="ew", padx=10, pady=9)
        entradas[campo.chave] = widget
        if not isinstance(widget, ttk.Combobox):  # Enter envia o cadastro a partir dos campos de texto
            widget.bind("<Return>", lambda evento: obter_dados())

    primeiro = next(iter(entradas.values()))
    primeiro.focus_set()


def obter_dados():
    valores = {chave: widget.get().strip() for chave, widget in entradas.items()}
    dados, erros = animais.validar_dados(especie_atual, valores)

    if erros:
        messagebox.showerror("Confira os dados", "\n".join(erros))
        return

    try:
        cadastrou = animais.cadastrar_animal(especie_atual, dados)
    except OSError as erro:
        messagebox.showerror("Erro", f"Não foi possível salvar o cadastro:\n{erro}")
        return

    if cadastrou:
        messagebox.showinfo("Sucesso", "Animal cadastrado com sucesso!")
        for widget in entradas.values():
            limpar_campo(widget)
        next(iter(entradas.values())).focus_set()
    else:
        rotulo = animais.rotulo_identificacao(especie_atual)
        identificacao = dados[animais.ESPECIES[especie_atual]["identificacao"]]
        messagebox.showwarning(
            "Atenção",
            f"Já existe um animal em {animais.ESPECIES[especie_atual]['titulo']} com este valor em "
            f"{rotulo}: {identificacao}.",
        )


# ----------------------------------------------------------------------- lista

def listar_animais(filtro=TODAS):
    limpar_tela()
    definir_menu_ativo("lista")

    lista = animais.listar_animais()
    linhas = [(posicao, animal) for posicao, animal in enumerate(lista)
              if filtro == TODAS or animal.get("Espécie") == filtro]
    quantidade = len(linhas)

    if quantidade == 1:
        resumo = "1 animal"
    else:
        resumo = f"{quantidade} animais"
    complemento = " Selecione uma linha para removê-la." if quantidade else ""
    titulo_tela("Lista de animais", f"{resumo} na lista.{complemento}")

    # Filtro por espécie
    barra_filtro = tk.Frame(frame_principal, bg=FUNDO)
    barra_filtro.pack(fill="x", padx=32, pady=(0, 12))
    tk.Label(barra_filtro, text="Espécie", font=FONTE_ROTULO, bg=FUNDO, fg=TEXTO_SUAVE).pack(side="left", padx=(0, 10))
    seletor = ttk.Combobox(barra_filtro, values=[TODAS] + list(animais.ESPECIES), state="readonly",
                           font=FONTE, width=26)
    seletor.set(filtro)
    seletor.pack(side="left", ipady=4)
    seletor.bind("<<ComboboxSelected>>", lambda evento: listar_animais(seletor.get()))

    if not linhas:
        cartao = criar_cartao(frame_principal)
        cartao.pack(fill="x", padx=32)
        tk.Label(cartao, text="Nenhum animal por aqui ainda.", font=("Segoe UI", 12, "bold"),
                 bg=CARTAO, fg=TEXTO).pack(anchor="w", padx=24, pady=(24, 2))
        tk.Label(cartao, text="Use Cadastrar Animal no menu para registrar o primeiro.", font=FONTE,
                 bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w", padx=24, pady=(0, 24))
        return

    # Colunas: resumo geral para "Todas", ou as colunas da espécie escolhida.
    if filtro == TODAS:
        colunas = ["Espécie", "Identificação", "Nome", "Sexo", "Idade", "Peso"]
        titulos = {"Idade": "Idade (anos)", "Peso": "Peso"}

        def valor_da_coluna(animal, coluna):
            if coluna == "Identificação":
                return animais.identificacao_de(animal)
            return animal.get(coluna, "")
    else:
        config = animais.ESPECIES[filtro]
        colunas = config["colunas"]
        titulos = {campo.chave: campo.rotulo for campo in config["campos"]}

        def valor_da_coluna(animal, coluna):
            return animal.get(coluna, "")

    rodape = tk.Frame(frame_principal, bg=FUNDO)
    rodape.pack(side="bottom", fill="x", padx=32, pady=(0, 24))
    BotaoArredondado(
        rodape,
        "Remover selecionado",
        lambda: remover_selecionado(tabela, lista, filtro),
        largura=220,
        cor=TERRA,
        cor_hover=TERRA_HOVER,
        fundo=FUNDO,
    ).pack(side="right")

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="both", expand=True, padx=32, pady=(0, 16))

    tabela = ttk.Treeview(cartao, columns=colunas, show="headings", selectmode="browse")
    for coluna in colunas:
        centralizado = coluna in ("Brinco", "Idade", "Peso", "Sexo", "Nº de aves")
        tabela.heading(coluna, text=titulos.get(coluna, coluna), anchor="center" if centralizado else "w")
        tabela.column(coluna, anchor="center" if centralizado else "w", minwidth=50,
                      width=LARGURAS.get(coluna, 110))

    def ajustar_colunas(evento=None):
        """Distribui a largura da tabela entre as colunas, na proporção de LARGURAS."""
        disponivel = tabela.winfo_width()
        if disponivel <= 1:
            return
        base = {c: LARGURAS.get(c, 110) for c in colunas}
        fator = disponivel / sum(base.values())
        for c in colunas:
            tabela.column(c, width=int(base[c] * fator))

    tabela.bind("<Configure>", ajustar_colunas)

    barra = ttk.Scrollbar(cartao, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=barra.set)
    barra.pack(side="right", fill="y")  # primeiro a barra, para ela não ser espremida
    tabela.pack(side="left", fill="both", expand=True)

    tabela.tag_configure("par", background="#F3F7EF")
    for ordem, (posicao, animal) in enumerate(linhas):
        tabela.insert(
            "",
            "end",
            iid=str(posicao),  # posição do animal na lista geral
            values=["" if valor_da_coluna(animal, c) is None else valor_da_coluna(animal, c) for c in colunas],
            tags=("par",) if ordem % 2 else (),
        )


def remover_selecionado(tabela, lista, filtro):
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showinfo("Atenção", "Selecione um animal na lista primeiro.")
        return

    animal = lista[int(selecionado[0])]
    if remover_com_confirmacao(animal.get("Espécie"), animais.identificacao_de(animal)):
        listar_animais(filtro)  # atualiza a tabela


# -------------------------------------------------------------------- consulta

def consultar_animais():
    limpar_tela()
    definir_menu_ativo("consultar")
    titulo_tela("Consultar animal", "Escolha a espécie e digite a identificação do animal.")

    cartao = criar_cartao(frame_principal)
    cartao.pack(fill="x", padx=32)

    linha = tk.Frame(cartao, bg=CARTAO)
    linha.pack(fill="x", padx=18, pady=20)

    primeira = list(animais.ESPECIES)[0]

    quadro_especie = tk.Frame(linha, bg=CARTAO)
    quadro_especie.pack(side="left", padx=10)
    tk.Label(quadro_especie, text="Espécie", font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE).pack(anchor="w")
    seletor = ttk.Combobox(quadro_especie, values=list(animais.ESPECIES), state="readonly",
                           font=FONTE, width=22)
    seletor.set(primeira)
    seletor.pack(ipady=5, pady=(4, 0))

    quadro_id = tk.Frame(linha, bg=CARTAO)
    quadro_id.pack(side="left", fill="x", expand=True, padx=10)
    rotulo_id = tk.Label(quadro_id, text=animais.rotulo_identificacao(primeira),
                         font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE)
    rotulo_id.pack(anchor="w")
    entrada = tk.Entry(quadro_id, font=FONTE, bg=CAMPO, fg=TEXTO, relief="flat", highlightthickness=1,
                       highlightbackground=BORDA, highlightcolor=VERDE_MATA, insertbackground=TEXTO)
    entrada.pack(fill="x", ipady=8, pady=(4, 0))
    entrada.focus_set()

    area_resultado = tk.Frame(frame_principal, bg=FUNDO)

    def trocou_especie(evento=None):
        rotulo_id.configure(text=animais.rotulo_identificacao(seletor.get()))
        limpar_widgets(area_resultado)
        entrada.delete(0, tk.END)

    seletor.bind("<<ComboboxSelected>>", trocou_especie)

    def buscar():
        limpar_widgets(area_resultado)
        especie = seletor.get()

        try:
            identificacao = animais.normalizar_identificacao(especie, entrada.get())
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return

        animal = animais.consultar_animal(especie, identificacao)
        if animal is None:
            messagebox.showinfo("Não encontrado", f"Nenhum animal encontrado em {especie} com esse número.")
            return

        resultado = criar_cartao(area_resultado)
        resultado.pack(fill="x")

        def remover_este():
            if remover_com_confirmacao(especie, identificacao):
                limpar_widgets(area_resultado)
                entrada.delete(0, tk.END)

        faixa = tk.Frame(resultado, bg=VERDE_FOLHA)
        faixa.pack(fill="x")
        titulo_faixa = animal.get("Nome") or f"{animais.rotulo_identificacao(especie)} {identificacao}"
        tk.Label(faixa, text=str(titulo_faixa), font=("Georgia", 18, "bold"),
                 bg=VERDE_FOLHA, fg="white").pack(side="left", padx=24, pady=16)
        BotaoArredondado(faixa, "Remover este animal", remover_este, largura=190, altura=38,
                         cor=TERRA, cor_hover=TERRA_HOVER, fundo=VERDE_FOLHA).pack(side="right", padx=(0, 20))
        tk.Label(faixa, text=animais.ESPECIES[especie]["titulo"], font=FONTE,
                 bg=VERDE_FOLHA, fg=LIMA).pack(side="right", padx=(0, 18))

        dados = tk.Frame(resultado, bg=CARTAO)
        dados.pack(fill="x", padx=14, pady=(14, 14))
        colunas = 4
        for coluna in range(colunas):
            dados.columnconfigure(coluna, weight=1, uniform="dados")
        for posicao, campo in enumerate(animais.ESPECIES[especie]["campos"]):
            valor = animal.get(campo.chave, "")
            bloco = tk.Frame(dados, bg=CARTAO)
            bloco.grid(row=posicao // colunas, column=posicao % colunas, sticky="nw", padx=10, pady=6)
            tk.Label(bloco, text=campo.rotulo, font=FONTE_ROTULO, bg=CARTAO, fg=TEXTO_SUAVE,
                     anchor="w", justify="left", wraplength=165).pack(anchor="w")
            tk.Label(bloco, text=str(valor) if valor != "" else "—", font=("Segoe UI", 13, "bold"),
                     bg=CARTAO, fg=TEXTO, anchor="w", justify="left", wraplength=165).pack(anchor="w")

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

# Roda do mouse nas telas com barra de rolagem
janela.bind_all("<MouseWheel>", rolar_com_mouse)
janela.bind_all("<Button-4>", rolar_com_mouse)
janela.bind_all("<Button-5>", rolar_com_mouse)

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
