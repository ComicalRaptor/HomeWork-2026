#reusing the last program

odd = int(input("enter and odd number:\n"))
even = odd + 1
numbers = range(0, even)

def AddOddNumbers(numbers):
    sum = 0
    for num in numbers:
        if num % 2 == 1:
            sum = sum + num

    print(sum)

AddOddNumbers(numbers)
