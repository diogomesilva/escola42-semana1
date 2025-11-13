from person import Person
import pytest

def test_person_initialization():
    p = Person("Alice", 30)
    assert p.name == "Alice"
    assert p.age == 30

def test_add_age():
    p = Person("Alice", 30)
    p.birthday()
    assert p.age == 31

def test_person_initialization_idade_menor_que_um():
    with pytest.raises(ValueError, match="Nao é permitido idade menor que 1"):
        p = Person("Alice", -30)

# def test_validar_idade_menor_que_um():
#     p = Person("Alice", -30)
#     assert p.validarIdade() == False