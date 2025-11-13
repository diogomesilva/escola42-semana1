import sys


def shirink(texto: str) -> str:
    """
    a funcao recebe um texto e retorna apenas os 8 primeiros caracteres
    """
    return texto[0:8]


def enlarge(texto: str) -> str:
    """
    a funcao recebe um texto e adiciona Z ate completar 8 caracteres
    """
    while len(texto) < 8:
        texto = texto + "Z"

    return texto


def main() -> None:

    if len(sys.argv) > 1:
        count = 1
        while count < len(sys.argv):
            texto = sys.argv[count]

            if len(texto) > 8:
                print(f"{shirink(texto)}")
            elif len(texto) < 8:
                print(f"{enlarge(texto)}")
            elif len(texto) == 8:
                print(f"{texto}\n")

            count = count + 1
    else:
        print("None")


if __name__ == "__main__":
    main()
