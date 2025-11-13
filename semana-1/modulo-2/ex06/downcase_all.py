import sys

def is_lower(texto: str) -> str:
    """
    a funcao recebe um texto e retorna ele como minusculo
    """
    return str.lower(texto)

def main() -> None:

    if len(sys.argv) > 1:
        count = 1
        while count < len(sys.argv):
            texto = sys.argv[count]
            # print(f"Argumento {count} : {texto} : {is_lower(texto)}")
            print(f"{is_lower(texto)}")
            count = count + 1
    else:
        print("None")

if __name__ == '__main__':
    main()