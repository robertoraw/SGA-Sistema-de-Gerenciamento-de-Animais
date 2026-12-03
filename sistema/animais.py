import json

def salvar_animais():
    with open("animais.json","w") as arquivo:
        json.dump(animais, arquivo)
        
def carregar_animais():
    try:
        with open("animais.json", "r") as arquivo:
            animais = json.load(arquivo)

        return animais
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

animais = carregar_animais() 

def cadastrar_animal(brinco, nome, raca, idade, peso):
    if brinco_existe(brinco):
        return False
    animal = {
        "Brinco": brinco,
        "Nome": nome,
        "Raça": raca,
        "Idade": idade,
        "Peso": peso
    }
    animais.append(animal)
    salvar_animais()

    return True


def listar_animais():
    return animais 

def consultar_animal(brinco):

    for animal in animais:
        if brinco == animal["Brinco"]:
            return animal

        
    return None

def remover_animal(brinco):

        for animal in animais:
            if brinco == animal["Brinco"]:
                animais.remove(animal)
                salvar_animais()
                return True


        return False

def brinco_existe(brinco):
    for animal in animais:
        if brinco == animal["Brinco"]:
            text = "Animal já existe no sistema"
            return True
    return False

resultado = consultar_animal(555)
print(resultado)

print(cadastrar_animal(777, "Teste", "Nelore", 2, 300))