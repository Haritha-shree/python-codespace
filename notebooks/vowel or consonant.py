char=input("Enter a single character:").lower()
if len(char)==1 and char.isalpha():
    if char in "aeiou":
        print(f"'{char}' is vowel.")
    else:
        print(f"'{char}' is cononant.")
else:
    print("Invalid input! please enter a single alphabetic character.")
      
