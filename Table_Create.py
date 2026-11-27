def tablecreate():
    file_name = input("name of table file?\n")

    with open(file_name, "w") as f:
        max = int(input("how many table lines?\n"))
        f.write(" x | y \n")
        for n in range(0,max):
           x = int(input("x value\n"))
           y = int(input("y value\n"))
           f.write(f"{x} | {y}\n")
    print(file_name, "has been made!")
