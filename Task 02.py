INCH_TO_CM = 2.54
inches = float(input("Enter the length in inches (negative value to quit): "))
while inches >= 0:
    centimeters = inches * INCH_TO_CM
    print(f"{inches} inches = {centimeters : .2f} cm")
    inches = float(input("Enter legth in inches (negative value to quit): "))
print("Program ended, bye bye")
