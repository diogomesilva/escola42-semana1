import sys
from typing import List


def square_even_numbers(quadrados: List[int]) -> List[int]:
    """
    a funcao recebe uma lista de inteiros e retorna o quadrados apenas de numeros pares
    """
    quadrados = [x**2 for x in quadrados if x % 2 == 0]

    return quadrados


def main() -> None:
    original_list = []
    original = []

    original = sys.argv[1].split()
    count = 0
    while count < len(original):
        original_list.append(int(original[count]))
        count = count + 1

    print(f"Squared evens: {square_even_numbers(original_list)}")


if __name__ == "__main__":
    main()
