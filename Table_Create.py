def tablecreate():
    file_name = input("name of table file?\n") + ".dat"

    with open(file_name, "w") as f:
        max = int(input("how many table lines?\n"))
        f.write("\tx\t|\ty\n")
        for n in range(0,max):
            x = int(input("x value\n"))
            y = int(input("y value\n"))
            f.write(f"\t{x}\t|\t{y}\n")
    print(file_name, "has been made!")
