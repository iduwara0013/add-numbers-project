from inputs import get_input
from calculator import add_numbers


while True:
    numbers = get_input()
    num1 = numbers[0]
    num2 = numbers[1]
    result = add_numbers(num1, num2)
    print("The sum of", num1, "and", num2, "is:", result)
    repeat = input("Do you want to add more numbers? (yes/no): ")
    if repeat == 'no':
        break
  

