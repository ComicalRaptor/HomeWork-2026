filename = input("which table file do you wish to open?\n") + ".dat"

def ReadTable(filename):
    xs = []
    ys = []
    with open(filename, "r") as table:
        for line in table:
            numbers = []


            for item in line.split():
                try:
                    numbers.append(float(item))
                except ValueError:
                    pass
            if len(numbers) < 2:
                continue

            xs.append(float(numbers[0]))
            ys.append(float(numbers[1]))

        print("x values:", xs)
        print("y values:", ys)

ReadTable(filename)
