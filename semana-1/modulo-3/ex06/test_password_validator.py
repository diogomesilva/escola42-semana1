import pytest
import password_validator

# def test_menor_oito_caratecteres():
#     assert password_validator.quantidadeCaractetes("1234") == False
#     assert password_validator.quantidadeCaractetes("1") == False
#     assert password_validator.quantidadeCaractetes("1234567") == False

# Testa senhas com mais de 16 caracteres
@pytest.mark.parametrize(
    "senha, esperado",
    [
        ("123456", False),                  # 06 caracteres
        ("1234567891123456789", False),     # 19 caracteres
        ("12345678", False),                # 08 caracteres
        ("1234g2@h", False),                # sem maiuscula
        ("1234R2@FF", False),               # sem minuscula
        ("afrdgd@h", False),                # sem digito
        ("1234g2eh", False),                # sem caractere especial
        ("1234 R2@h", False),               # com espaço em branco
        ("1234R2@h", True),                 # senha OK
        ("12d&fR2@h", True)                 # senha OK
    ]
)
def test_is_valid_password(senha, esperado):
    # Verifica se a função retorna False para senhas com mais de 16 caracteres
    assert password_validator.is_valid_password(senha) == esperado

# def test_menor_dezesseis_caracteres(senha, esperado):
#     # Verifica se a função retorna False para senhas com mais de 16 caracteres
#     assert password_validator.quantidadeCaractetes(senha) == esperado
    
# def test_menor_dezesseis_caratecteres():
#     assert password_validator.quantidadeCaractetes("12345678911234567") == False
#     assert password_validator.quantidadeCaractetes("123456789112345678") == False
#     assert password_validator.quantidadeCaractetes("1234567891123456789") == False

# def test_nao_possui_letra_maiuscula():
#     assert password_validator.letraMaiuscula("asdasdasd") == False
#     assert password_validator.letraMaiuscula("12132312") == False
#     assert password_validator.letraMaiuscula("dfgdreter@@@") == False

# def test_possui_letra_maiuscula():
#     assert password_validator.letraMaiuscula("asdaDsdasd") == True
#     assert password_validator.letraMaiuscula("12132A312") == True
#     assert password_validator.letraMaiuscula("dfgdRreter@@@") == True

# def test_nao_possui_letra_minuscula():
#     assert password_validator.letraMinuscula("ASJHADSJKAHDKSJAHD") == False
#     assert password_validator.letraMinuscula("12132312") == False
#     assert password_validator.letraMinuscula("ASJHA1223@@@") == False

# def test_possui_letra_minuscula():
#     assert password_validator.letraMinuscula("ASJdHADSJKAHDKSJAHD") == True
#     assert password_validator.letraMinuscula("1213x2312") == True
#     assert password_validator.letraMinuscula("ASrJHA1223@@@") == True

# def test_nao_possui_digito():
#     assert password_validator.digito("ASJHADSJKAHDKSJAHD") == False
#     assert password_validator.digito("@$de&") == False
#     assert password_validator.digito("ASJHA@@@") == False

# def test_possui_digito():
#     assert password_validator.digito("ASJH6ADSJKAHDKSJAHD") == True
#     assert password_validator.digito("@$d7e&") == True
#     assert password_validator.digito("ASJH0A@@@") == True

# def test_nao_possui_caractere_especial():
#     assert password_validator.caracterEspecial('hjuekksjhdj') == False
#     assert password_validator.caracterEspecial("1ireewkwejr") == False
#     assert password_validator.caracterEspecial("48dieruiuieruieur") == False

# def test_possui_caractere_especial():
#     assert password_validator.caracterEspecial("@@") == True
#     assert password_validator.caracterEspecial("1ire!ewkwejr") == True
#     assert password_validator.caracterEspecial("48di1erui@uier!uieur") == True

# def test_nao_possui_espaco_em_branco():
#     assert password_validator.espacoBranco("@@") == True
#     assert password_validator.espacoBranco("1ire!ewkwejr") == True
#     assert password_validator.espacoBranco("48di1erui@uier!uieur") == True

# def test_possui_espaco_em_branco():
#     assert password_validator.espacoBranco("@ @") == False
#     assert password_validator.espacoBranco(" 1ire!ewkwejr") == False
#     assert password_validator.espacoBranco("48di1erui@uier!uieur ") == False
