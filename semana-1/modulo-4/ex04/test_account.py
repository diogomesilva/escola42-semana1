import pytest
from account import Account


def test_account_initialization() -> None:
    ac = Account(1, "123.456.789-10")
    assert ac.account_id == 1
    assert ac.cpf == "123.456.789-10"


def test_account_nao_initialization() -> None:
    with pytest.raises(TypeError) as exec_info:
        Account(1, 0, "123")

    assert (
        "A classe aceita apenas os valores (account_id: int, cpf: string) na inicializacao, porem recebeu "
        in str(exec_info.value)
    )
