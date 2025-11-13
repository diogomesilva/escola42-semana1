import sys

def is_positive(number: int) -> bool:
    """
    a funcao recebe um numero e retorna um boleano
    """
    return number > 0

def main(number: str) -> None:

    print(f"{is_positive(int(number))}")
    # print(f"{is_positive(int(1))}")
    # print("teste")

if __name__ == '__main__':
    main(sys.argv[1])