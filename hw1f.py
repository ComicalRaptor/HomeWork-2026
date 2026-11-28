odd_numbers = []
count = 1
print("enter 5 odd numbers:\n")

for n in range(0,5):
    while True:
        number = int(input(f"{count}:\t"))
        if number % 2 == 0:
            print("Enter odd numbers only please.")
        else:
            count += 1
            break
    
    odd_numbers.append(int(number))
#the above was originally much simpler but i got invested and that is the result...
with open("odd_in.dat", "w") as f:
    for num in odd_numbers:
        f.write(f"{num}\n")

print("odd_in.dat created, moving on to stage 2")

count = 1

with open("odd_out.dat", "w") as o, open("odd_in.dat", "r") as i:
    for line in i:
        sum = 0
        num = int(line) + 1
        for n in range(1, num, 2):
            sum += n
        num = num - 1
        o.write(f"{count}:\t{num}, {sum}\n")
        print(f"line {count} written..." )
        count += 1

print("odd_out.dat created please check files")