from typing import Any


class Account:
    """
    cria um objeto conta com 4 atributos
    dois publicos e dois privados
        - account_id: int -> publico
        - cpf: string -> publico
        - balance: () -> privado
        - operations: [] -> privado (list)
    """

    def __init__(self, *args: Any) -> None:
        if len(args) != 2:
            raise TypeError(
                f"A classe aceita apenas os valores (account_id: int, cpf: string) na inicializacao, porem recebeu {len(args)}."
            )

        account_id, cpf = args

        self.account_id = account_id
        self.cpf = cpf
