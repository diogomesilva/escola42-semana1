# import pytest
import utils


def test_nao_valorInteiro() -> None:
    assert not utils.valorInteiro("abc")
