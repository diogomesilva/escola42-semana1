# import sys
import string

def is_valid_password(pwd: str) -> bool:
    """
        funcao que valida se a senha informada esta dentro do padrao pré determinado

        • mínimo de 8 caracteres
        • máximo de 16 caracteres
        • conter ao menos uma letra maiúscula
        • conter ao menos uma letra minúscula
        • conter ao menos um dígito
        • conter ao menos um caractere especial
        • Não conter espaços em branco
    """
    return all([quantidadeCaractetes(pwd), letraMaiuscula(pwd), letraMinuscula(pwd), digito(pwd), caracterEspecial(pwd), espacoBranco(pwd)])

def quantidadeCaractetes(pwd: str) -> bool:
    """
        funcao resposavel por validar quantidade de caracteres de senha
    """

    tamanho_pwd: int = 0
    tamanho_pwd = len(pwd)

    # print(f"{tamanho_pwd}")
    if tamanho_pwd < 8 or tamanho_pwd > 16:
        # print("erro")
        return False
    else:
        # print("sucesso")
        return True

def letraMaiuscula(pwd: str) -> bool:
    """
        funcao que verifica a existencia de ao menos uma letra maiuscula
    """
    
    if any(char.isupper() for char in pwd):
        return True
    else:
        return False
    
def letraMinuscula(pwd: str) -> bool:
    """
        funcao que verifica a existencia de ao menos uma letra minuscula
    """
    
    if any(char.islower() for char in pwd):
        return True
    else:
        return False

def digito(pwd: str) -> bool:
    """
        funcao que verifica a existencia de ao menos um digito
    """
    
    if any(char.isdigit() for char in pwd):
        return True
    else:
        return False

def caracterEspecial(pwd: str) -> bool:
    """
        funcao que verifica a existencia de ao menos um caractere especial
    """
    # print(f"{pwd}")
    # if pwd in string.punctuation:
    if any(char in string.punctuation for char in pwd):
        return True
    else:
        return False

def espacoBranco(pwd: str) -> bool:
    """
        funcao que verifica a existencia de espaço em branco
    """
    # print(f"{pwd}")
    # if pwd in string.punctuation:
    if any(char.isspace() for char in pwd):
        return False
    else:
        return True

# if __name__ == "__main__":
#     # quantidadeCaractetes(sys.argv[1])
#     # caracterEspecial(sys.argv[1])
#     try:
#         if is_valid_password(sys.argv[1]):
#             print("Senha OK")
#         else:
#             print("Senha fora do padrao")
#     except Exception as e:
#         print(f"{e}")
