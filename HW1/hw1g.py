import math
with open("dummy1.dat", "w") as f:
    f.write("hello world 21.2 12.1\nhow do 1.7 123.5\nyou obfuscate 0.004 19.5")

total = 0
count = 1

with open("dummy1.dat", "r") as i, open("dummy2.dat", "w") as o:
    for line in i:
        numbers = []

        for item in line.split():
            try:
                numbers.append(float(item))
            except ValueError:
                pass

        if len(numbers) < 2:
            continue

        number2 = numbers[1]
        exp = math.exp(number2)

        o.write(f"{count}\t{number2}\t{exp}\n")

        total += sum(numbers)
        count += 1

    o.write(f"Sum:\t{total}\n")
