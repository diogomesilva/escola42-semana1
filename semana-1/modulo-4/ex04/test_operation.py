# def test_person_initialization_idade_menor_que_um():
#     with pytest.raises(ValueError, match="Nao é permitido idade menor que 1"):
#         p = Person("Alice", -30)

from operation import Operation
import pytest


def test_operation_initialization() -> None:
    o = Operation(11_222_00, "ATM Deposit")
    assert o.cents == 11_222_00
    assert o.description == "ATM Deposit"


def test_operation_nao_initialization() -> None:
    # with pytest.raises(ValueError, match="A Classe aceita somente os valores (Cent e Operation) na inicializacao"):
    #     o = Operation(100, "Credit", "ATM Deposit")

    with pytest.raises(TypeError) as exec_info:
        Operation(100, "Credit", "ATM Deposit")

    erro = exec_info.value  # instancia da execao TypeError
    mensagem = str(erro)

    assert (
        "A Classe aceita somente os valores (Cent e Operation) na inicializacao"
        in mensagem
    )


def test_argumentos_cents_invalido() -> None:
    with pytest.raises(TypeError) as exec_info:
        Operation("12", "ATM Deposit")

    assert "Cents deve ser int" in str(exec_info.value)


def test_argumentos_description_invalido() -> None:
    with pytest.raises(TypeError) as exec_info:
        Operation(11, 10)

    assert "Description deve ser str" in str(exec_info.value)


def test_cents_maior_zero() -> None:
    with pytest.raises(ValueError) as exec_info:
        Operation(0, "ATM Deposit")

    assert "Cents não pode receber valo zero na inicializacao" in str(exec_info.value)
