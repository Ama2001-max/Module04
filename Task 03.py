numbers =  []
while True:
    user_input = input("Enter a number (Press enter to quit): ")
    if user_input == "":
        break
    try:
        number = float (user_input)
        numbers.append(number)
    except ValueError:
        print("Invalid input, please enter a number.")
if numbers :
    smallest = min(numbers)
    largest = max(numbers)
    print(f"smallest number is : {smallest}")
    print(f"largest number is : {largest}")
else :
    print("No numbers were entered.")