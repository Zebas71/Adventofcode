from  pathlib import Path
import numpy as np

folder = Path("./")
input_file = list(folder.iterdir())

for file in input_file:
    if file.is_file() and file.suffix == ".txt":
        with open(file, "r", encoding = "utf-8") as input_txt:
            my_input = input_txt.read()
            matriz = [list(x) for x in my_input.split()]
            #matriz = [[list(x) for x in i.split()] for i in my_input.strip().splitlines()]

row = len(matriz)
col = len(matriz[0])
cuadrados = 0
cuadrados_desp = 0
for i in range(row):
    for j in range(col):
        if matriz[i][j] != '#':
            continue

        distancia = min(row - i, col - j)

        for x in range(1, distancia):
            # Busca cuadrados perfectos    
            if (matriz[i + x][j]  == '#' and
                matriz[i][j + x] == '#' and 
                matriz[i + x][j + x] == '#'
            ):
                cuadrados += 1
    
        for x in range(1, j + 1):
            for y in range(1, col - j):       
                # Busca cuadrados rotados
                if i + x + y >= row:
                    break

                if (matriz[i + x][j + y] == '#' and
                    matriz[i + x + y][j + y - x] == '#' and
                    matriz[i + y][j - x] == '#'
                ):
                    cuadrados_desp += 1
        print(matriz[i][j], end=" ")
    print()

print(f"Cuadrados perfectos en total: ",{cuadrados})
print(f"Cuadrados desviados en total: ",{cuadrados_desp})
print(f"Cuadrados perfectos y desviados en total: ",{cuadrados + cuadrados_desp})