import utils
from typing import Any


class Operation:
    """
    cria um objeto Operation com tres atributos
        - cents: int
        - operation_type: string
        - description: string

    a classe não pode ser criada nos seguintes cenarios:
        - cents igual a zero
        - cents recebendo algo diferente de int
        - desctiption recebendo algo diferente de string
    """

    # def __init__(self, cents: int, description: str):
    def __init__(self, *args: Any) -> None:
        # self.cents = cents
        # self.description = description

        if len(args) != 2:
            raise TypeError(
                f"A Classe aceita somente os valores (Cent e Operation) na inicializacao, porem recebeu {len(args)}."
            )

        cents, description = args

        if not isinstance(cents, int):
            raise TypeError(f"Cents deve ser int, recebido {type(cents).__name__}")

        if not isinstance(description, str):
            raise TypeError(
                f"Description deve ser str, recebido {type(description).__name__}"
            )

        self.cents = cents
        self.description = description

        if self.cents == 0:
            raise ValueError("Cents não pode receber valo zero na inicializacao")

        if args[0] > 0:
            self.operation_type = "credit"
        else:
            self.operation_type = "debit"

    def __str__(self) -> str:
        return f"{utils.format_cents(self.cents)} ({self.description})"

    def __repr__(self) -> str:
        return f"Operation(cents={self.cents}, operation_type='{self.operation_type}', description='{self.description}')"
