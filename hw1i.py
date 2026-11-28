#grabbed Table_Create.py that i made for the prior problem
import math
file_name = input("name of table file?\n") + ".dat"

with open(file_name, "w") as f:
    f.write(f"\tx\t|\ty\n")
    min = int(input("Insert Minimum X-Value:\n"))
    while True:
        max = int(input("Input Maximum X-Value:\n"))
        if max <= min:
            print("max should be greater than min")
        else:
            break
    step = float(input("How much should each step be?\n"))
    m = int(1 / step)
    x = [round(num * step, 1) for num in range(min * m, max*m + 1)]
    for num in x:
        y = round(math.exp(-num ** 4), 5)
        f.write(f"\t{num}\t|\t{y}\n")
print(file_name, "has been made!")
