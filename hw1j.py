import numpy as np

print("enter 5 odd numbers:\n")
number = [int(input(f"{n+1}:\t")) for n in range(0,5)]   
odd_numbers = np.array(number, dtype=int)

with open("odd_in2.dat", "w") as i:
    for num in odd_numbers:
        i.write(f"{num}\n")

print("odd_in2.dat created, moving on to stage 2")

nums = np.loadtxt("odd_in2.dat", dtype=int)
r = nums + 1
odd_counts = (r // 2)
sums = odd_counts ** 2
with open("odd_out2.dat", "w") as o:
    for count, (n, s) in enumerate(zip(nums, sums), start=1):
        o.write(f"{count}:\t{n}, {s}\n")
        print(f"line {count} written...")

print("odd_out2.dat created — please check files")
