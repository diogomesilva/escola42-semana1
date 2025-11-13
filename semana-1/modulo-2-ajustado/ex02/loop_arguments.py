import sys

# print(f"Nome Script: {sys.argv[0]}")
# print(f"Numeros argumentos: {len(sys.argv) - 1}")

count = 0
while count < len(sys.argv):
    # print(f"Argumento {count} : {sys.argv[count]}")
    print(f"{sys.argv[count]}")
    count = count + 1