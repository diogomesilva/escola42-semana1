# import sys


def format_names(nomes: dict[str, str]) -> None:
    
    """
    a funcao recebe um dicionario de nomes e muda a primeira letra
    para maiúsculo
    """
    names = []
    # names.append([nome.capitalize() for nome in nomes])
    for chave, valor in nomes.items():
        chave_cap = chave.capitalize() if isinstance(chave, str) else str(chave)
        valor_cap = valor.capitalize() if isinstance(valor, str) else str(valor)
        names.append(f"{chave_cap} {valor_cap}")
    
    print(names)


# def capitalizar_valores(dicionario) -> list[str]:
#     """
#     Recebe um dicionário e retorna uma lista com os
#     valores capitalizados para todas as chaves cujo valor seja uma string.
#     """
#     return [
#         valor.capitalize() for valor in dicionario.values() if isinstance(valor, str)
#     ]


# def main() -> None:
#     # print(f"{sys.argv}")
#     print(f"{format_names(sys.argv)}")
#     # print(f"{capitalizar_valores(sys.argv)}")
