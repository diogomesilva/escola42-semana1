from typing import Any


def add(a: int, b: int) -> int:
    """
    a funcao recebe dois valores e realiza a soma
    """
    return a + b


def subtract(a: int, b: int) -> int:
    """
    a funcao recebe dois valores e realiza a subtracao
    """
    return a - b


def multiply(a: int, b: int) -> int:
    """
    a funcao recebe dois valores e realiza a multiplicacao
    """
    return a * b


def divide(a: int, b: int) -> float:
    """
    a funcao recebe dois valores e realiza a divisao

    quando o divisor for zero a funcao lança o erro "Cannot divide by zero"
    """
    try:
        if b == 0:
            #
            raise ValueError("Cannot divide by zero")  # ← ESSENCIAL!
        else:
            return a / b
    except ValueError as e:
        raise e


def power(base: int, expoente: int) -> Any:
    """
    a funcao recebe dois valores e o calculo do expoente
    """
    return pow(base, expoente)


# if __name__ == "__main__":
#     # print("teste")
#     # print(f"{divide(9, 4)}")
#     # print(f"{divide(10, 2)}")

#     # utilizo o try nesse trecho para tratar o erro devolvido por qualquer funcao
#     try:
#         print(f"{add(1, 1)}")
#         print(f"{subtract(5, 2)}")
#         print(f"{subtract(10, 15)}")
#         print(f"{multiply(9, 2)}")
#         print(f"{divide(9, 2)}")
#         print(f"{divide(9, 4)}")
#         print(f"{power(2, 3)}")
#         print(f"{divide(9, 0)}")
#     except Exception as e:
#         print(f"{e}")
