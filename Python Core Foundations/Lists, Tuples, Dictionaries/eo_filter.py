numbers = input("Enter a list of numbers: ").split()
numbers = [int(num) for num in numbers]
even = [num for num in numbers if num % 2 == 0]
odd = [num for num in numbers if num % 2 != 0]
print("Even numbers:", even)
print("Odd numbers:", odd)