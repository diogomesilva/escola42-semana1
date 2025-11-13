# def format_names(nomes: dict[str, str]) -> list[str]:
#     names = []
#     # names.append([nome.capitalize() for nome in nomes])
#     for chave, valor in nomes.items():
#         chave_cap = chave.capitalize() if isinstance(chave, str) else str(chave)
#         valor_cap = valor.capitalize() if isinstance(valor, str) else str(valor)
#         names.append(f"{chave_cap} {valor_cap}")
#     return names

def average(classe: dict[str, float]) -> float:
    """
    a funcao recebe um dicionario de nomes e notas
    recupera todas as notas e devolve a media da classe
    quando nao recebe nenhuma nota retorna zero (0)

    C0 = {} 
    C1 = {"diogo": 0} 
    B3 = {"a": 18, "b": 15, "c": 8, "d": 9}
    C3 = {"a": 17, "b": 15, "c": 8, "d": 13}
    C4 = {"diogo": ""}
    C3 = {"a": 17, "b": 15, "c": "", "d": 13}

    print(f"Average for class C4: {average(C4)}.")
    """

    media: float = 0

    if len(classe) > 0:
        totalNota: float = 0

        for nota in classe.values():
            if isinstance(nota, float) or isinstance(nota, int):
                totalNota = totalNota + nota
            else:
                return 0

        media = totalNota / len(classe)

    return media

    # return media
    # print(f"{media}")

    # print(f"Average for class: {average(classe)}")
