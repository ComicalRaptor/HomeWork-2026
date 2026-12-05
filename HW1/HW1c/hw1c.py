numbers = range(0,1000)

def AddOddNumbers(numbers):
    sum = 0
    for num in numbers:
        if num % 2 == 1:
            sum = sum + num

    print(sum)

AddOddNumbers(numbers)