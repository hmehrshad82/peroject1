nums = input("Enter the numbers: ")

numbers = list(map(int, nums.split()))

numbers.sort()

if 100 in numbers:
    print(numbers)
else:
    print("Error!")    