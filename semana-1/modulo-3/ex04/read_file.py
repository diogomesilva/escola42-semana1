import sys

if __name__ == "__main__":
    
    try:
        arquivo: str = sys.argv[1]

        # print(f"{arquivo}")

        file = open(arquivo,'r')

        for line in file:
            print(line, end='')
        # print(f"{file.readline()}")
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado.")
    except IsADirectoryError:
        print("Erro: O argumento enviado é um diretório")
    except Exception as e:
        print(f"Erro inesperado: {type(e).__name__}")
        # print(f"{type(e).__name__}")