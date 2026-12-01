from collections import Counter
import math

try:
    file_name = "input.txt"
    with open(file_name, encoding = "utf-8") as input_file:
        values = [int(i.strip()) for i in input_file if i.strip()]

    count = Counter(values)
    top_three = count.most_common(3)
    low_three = count.most_common()[:-4:-1]

    prod_top = math.prod(value for value, total in top_three)
    prod_low = math.prod(value for value, total in low_three)

    print(prod_top, "\n", prod_low)

except Exception as ex:
    print(f"Ocurrió un error: {ex}")