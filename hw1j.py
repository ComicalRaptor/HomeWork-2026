import numpy as np


count = 1
print("enter 5 odd numbers:\n")
number = [int(input(f"{n+1}:\t")) for n in range(0,5)]   
odd_numbers = np.array(number, dtype=int)

with open("odd_in2.dat", "w") as f:
    for num in odd_numbers:
        f.write(f"{num}\n")

print("odd_in2.dat created, moving on to stage 2")

count = 1

with open("odd_out2.dat", "w") as o, open("odd_in2.dat", "r") as i:
    for line in i:
        sum = 0
        num = int(line) + 1
        for n in range(1, num, 2):
            sum += num
        o.write(f"{count}:\t{num}, {sum}\n")
        count += 1

print("odd_out2.dat created please check files")