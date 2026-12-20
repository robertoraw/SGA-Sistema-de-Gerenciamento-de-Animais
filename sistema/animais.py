import json
import os
import shutil
from datetime import datetime

# O arquivo de dados fica na mesma pasta deste código,
# não importa de onde o programa seja executado.
CAMINHO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "animais.json")
CAMINHO_BACKUP = CAMINHO + ".bak"

# Se houver problema ao carregar o arquivo, a mensagem fica aqui
# para a interface exibir ao usuário.
aviso_carregamento = None


def salvar_animais():
    """Grava num arquivo temporário e só depois substitui o original,
    para que uma falha no meio da gravação não corrompa os dados."""
    temporario = CAMINHO + ".tmp"
    with open(temporario, "w", encoding="utf-8") as arquivo:
        json.dump(animais, arquivo, ensure_ascii=False, indent=4)
    os.replace(temporario, CAMINHO)


def _guardar_backup():
    """Copia o animais.json problemático para animais.json.bak.
    Se já existir um .bak, usa um nome com data e hora para não sobrescrevê-lo."""
    destino = CAMINHO_BACKUP
    if os.path.exists(destino):
        carimbo = datetime.now().strftime("%Y%m%d_%H%M%S")
        destino = f"{CAMINHO}.{carimbo}.bak"
    shutil.copy2(CAMINHO, destino)
    return destino


def carregar_animais():
    global aviso_carregamento

    if not os.path.exists(CAMINHO):
        return []

    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if not isinstance(dados, list):
            raise ValueError("O conteúdo do arquivo não é uma lista.")

        return dados

    except ValueError:
        # JSONDecodeError e UnicodeDecodeError são tipos de ValueError.
        # Antes de devolver a lista vazia, guarda uma cópia do arquivo ruim.
        try:
            destino = _guardar_backup()
            aviso_carregamento = (
                "O arquivo animais.json estava corrompido e não pôde ser lido.\n\n"
                f"Uma cópia dele foi guardada em:\n{destino}\n\n"
                "O sistema iniciou com a lista vazia. Seus dados antigos "
                "não foram perdidos e podem ser recuperados a partir da cópia."
            )
        except OSError:
            aviso_carregamento = (
                "O arquivo animais.json estava corrompido e não pôde ser lido, "
                "e não foi possível criar uma cópia de segurança.\n\n"
                "Feche o programa e confira o arquivo antes de cadastrar "
                "novos animais, pois ele será sobrescrito."
            )
        return []


animais = carregar_animais()


def brinco_existe(brinco):
    return any(animal["Brinco"] == brinco for animal in animais)


def cadastrar_animal(brinco, nome, raca, idade, peso):
    """Devolve True se cadastrou, False se o brinco já existe.
    Se não conseguir salvar no disco, desfaz o cadastro e repassa o erro (OSError)."""
    if brinco_existe(brinco):
        return False

    animal = {
        "Brinco": brinco,
        "Nome": nome,
        "Raça": raca,
        "Idade": idade,
        "Peso": peso,
    }
    animais.append(animal)

    try:
        salvar_animais()
    except OSError:
        animais.remove(animal)
        raise

    return True


def listar_animais():
    return animais


def consultar_animal(brinco):
    for animal in animais:
        if animal["Brinco"] == brinco:
            return animal
    return None


def remover_animal(brinco):
    """Devolve True se removeu, False se o brinco não existe.
    Se não conseguir salvar no disco, desfaz a remoção e repassa o erro (OSError)."""
    for indice, animal in enumerate(animais):
        if animal["Brinco"] == brinco:
            animais.pop(indice)
            try:
                salvar_animais()
            except OSError:
                animais.insert(indice, animal)
                raise
            return True
    return False
