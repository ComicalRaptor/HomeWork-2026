filename = input("which table file do you wish to open?\n") + ".dat"

def ReadTableComp(filename):
    with open(filename, "r") as table:
        lines = table.readlines()[1:]
        coords = [line.split() for line in lines if line.strip()]

        xs = [num[0] for num in coords]
        ys = [num[2] for num in coords]
    print(f"x values: {xs}")
    print(f"y values: {ys}")
    
ReadTableComp(filename)
