
class Person:
    """
        cria objeto pessoa com as variaveis name e age
        validacoes
            * nao permite idade menor que 1
    """
    def __init__(self, name: str, age: int):
        if age < 1:
            raise ValueError("Nao é permitido idade menor que 1")
        
        self.name = name
        self.age = age
        
    def birthday(self) -> None:
        self.age = self.age +1
    
