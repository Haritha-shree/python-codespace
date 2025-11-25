marks=float(input("Enter the marks of the student (0-100):"))
if 90<=100:
    grade="A"
elif 80<= marks <90:
    grade="B"
elif 70<= marks <80:
    grade="C"
elif 60<= marks <70:
    grade="D"
elif 0<= marks <60:
    grade="F"
else:
    grade=None
if grade:
    print(f"The student's gradee is: {grade}")
else:
    print("Invalid marks entered! plese enter a value between 0 and 100.")
