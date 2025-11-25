def save_contact():
    with open("Contacts.txt", "a") as file:
        Name=input("Enter Name:")
        Phone=input("Enter Phone:")
        Email=input("Enter Email:")
        file.write(f"{Name}, {Phone}, {Email}\n")
        print("Contact saved! you can view thw formatted contact list in 'contacts.txt'.")

def format_and_save_contact():
    try:
        with open("Contacts.txt", "r") as file:
            lines=file.readlines()
        with open("Contacts.txt", "w") as files:
            file.write(f"{'line':<5} {'Name':<20} {'Phone':<25}  {'Email Id':<25}\n{'-'*65}\n")
            for i, line in enumerate (line, 1):
                Name, Phone,Email=line.strip().split(",")
                file.write(f"{i:<5} {Name:<20} {Phone:<15} {'Email Id':<25}\n")
        print("Contacts formatted and saved to 'Contacts.txt'.")
    except FileNotFoundError:
        print("No contacts found.save a contact first.")
        
while True:
    choice=input("\n EMPLOYEE CONTACT DETAILS ENTRY USING FILES\n\n 1.Save Contact\n 2.format and save contact\n 3.exit\n Enter choice:")
    if choice=="1":
        save_contact()
    elif choice=="2":
        format_and_save_contact()
    elif choice=="3":
        break
    else:
        print("Invalid choice.Try Again!")