import sys

if __name__ == "__main__":
    valor: str = sys.argv[1]

    try:
        print(f"{float(valor)}")
    except ValueError:
        print("conversion impossible")
    except Exception as e:
        print(f"{e}")
