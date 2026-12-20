from  pathlib import Path
import random

def obtain_pattern(pattern: str) -> str:
    total_char = len(pattern)

    for i in range(1, total_char + 1):
        new_pattern = []
        is_diff = True

        for j in range(i):
            columna = pattern[j::i]
            colores = set(columna) - {"?"}

            if len(colores) > 1:
                is_diff = False
                break
            elif len(colores) == 1:
                new_pattern.append(colores.pop())
            else:
                new_pattern.append(random.choice("roygbv"))
        
        if is_diff:
            return "".join(new_pattern)
    
    return pattern


folder = Path("./")
input_file = list(folder.iterdir())

for file in input_file:
    if file.is_file() and file.suffix == ".txt":
        with open(file, "r", encoding = "utf-8") as input_txt:
            values = [str(i.strip()) for i in input_txt if i.strip()]
            values_line = "".join(values)
            # my_input = input_txt.read()
            # input_ = "roygbv"

total = 0
for strings in values:
    patron = obtain_pattern(strings)
    total += len(patron)
    print(f"{strings} -> Pattern: '{patron}' = {len(patron)} total instructions")

print(f"Total con saltos de linea: {total}")

print(f"Total completa en una sola linea: {len(obtain_pattern(values_line))}")