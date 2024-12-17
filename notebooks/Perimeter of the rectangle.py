def calculator_perimeter(length,width):
    perimeter=2*(length+width)
    return perimeter
length=float(input("Enter th length of the rectangle:"))
width=float(input("Enter the width of the rectangle:"))
perimeter=calculator_perimeter(length,width)
print(f"The perimeter of the rectangle is:{perimeter} ")