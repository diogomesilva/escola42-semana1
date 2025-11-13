import sys

def is_upper(texto: str) -> bool:
    """
    a funcao recebe um texto e valida se é maiusculo
    """
    return str.isupper(texto)

def is_number(texto: str) -> bool:
    """
    a funcao recebe um texto e valida se é numerico
    """
    return str.isdigit(texto)

def is_ascii(texto: str) -> bool:
    """
    a funcao recebe um texto e valida se é ascii
    """
    return str.isascii(texto)

def is_alpha(texto: str) -> bool:
    """
    a funcao recebe um texto e valida se é alphanumérico
    """
    return str.isalnum(texto)

def main(texto: str) -> None:

    print(f"São maiúsculas? {is_upper(texto)}")
    print(f"É numérico? {is_number(texto)}")
    print(f"É ascii? {is_ascii(texto)}")
    print(f"É alfanumérico? {is_alpha(texto)}")

if __name__ == '__main__':
    main(sys.argv[1])