from  pathlib import Path

folder = Path("./")
input_file = list(folder.iterdir())

for file in input_file:
    if file.is_file() and file.suffix == ".txt":
        with open(file, encoding = "utf-8") as input_file:
            my_input = file.read_text()
            input_ = "roygbv"

# input_ = "roygbv"
# my_input = "rvvvbg"
ordered_input = "rvbgyo"
new_input = sorted(my_input, key = ordered_input.index)

pivote = input_[0]
total = 0
for indice in my_input:
    i = input_.index(pivote)
    j = input_.index(indice)

    distancia = (j - i) % len(input_)
    if distancia == 0:
        distancia = len(input_)
    
    total += distancia
    pivote = indice

print(f"Distancia: {total}")

pivote = input_[0]
total = 0
for indice in new_input:
    i = input_.index(pivote)
    j = input_.index(indice)

    distancia = (j - i) % len(input_)
    if distancia == 0:
        distancia = len(input_)
    
    total += distancia
    pivote = indice

print(f"Distancia máxima: {total}")

# try:


# except Exception as ex:
#     print(f"Ocurrió un error: {ex}")