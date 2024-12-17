char=input("Enter a single character:")
if len(char)==1:
    if char.isupper():
        print(f"'{char}' is an uppercase letter.")
    elif char.islower():
        print(f"'{char}' is an lowecase letter.")
    elif char.isdigit():
        print(f"'{char}' is an digit.") 
    else:
        print(f"'{char}' is a special character.")
else:
    print("Invalid input! Please enter a single character.")        