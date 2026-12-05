total = int(input("enter a large odd number:\n"))

def AddOddNumbers(total):
    if total % 2 == 0:
        print("enter an odd number not an even one")
    else:
        sum = 0
        for n in range(1, total + 1, 2):
            sum += total
    print(f"sum of odd numbers up to {total} is: {sum}")

AddOddNumbers(total)