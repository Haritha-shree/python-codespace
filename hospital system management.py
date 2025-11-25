patient=[]
def manage_patient(action):
    if action=="add":
        patient.append({'Id':input("Enter patient Id:"),'Name':input("Enter patient name:"),'Age':input("Enter patient Age:"),'Disease':input("Enter patient Disease:")})
        print("patient added successfully!")
    elif action=="display":
        print("\n----LIST OF PATIENT----")
        if not patient:
            print("No patient in the system:")
        else:
            for p in patient:
                 print(f"Id:{p['Id']},Name:{p['name']},Age:{p['Age']},Disease:{p['Disease']}")
                 print()
    elif action=='Search':
        patient_Id=input("Enter patient Id to search:")
        for p in patient:
            if p['Id']==patient_id:
                print(f"\n Id:{p['Id']},Name:{p['Name']},Age:{p['Age']},Disease:{p['Disease']}\n")
                return
            print("\n Patient not Found!\n")
    elif action=='delete':
        patient_id=input("Enter patient Id:")
        for p in patient:
            if p['id']==patient_id: 
                patient.remove(p)
                print("\n Patient  deleted successfully!\n")
def main():
    action={'1':'add','2':'display','3':'search','4':'deleted'}
    while True:
        print("\n======HOSPITAL SYSTEM MANAGEMENT=====")
        print("1.Add Patient")
        print("2.Display Patient")
        print("3.Search Patient")
        print("4.delete Patient")
        print("5.exit")
        choice=input("Enter your choice (1-5):")
        if choice in action:
            manage_patient(action[choice])
        elif choice=='5':
            print("\n Thank you for using the system.Good bye!\n")
            break
        else:
            print("\n Invalid choice,please try again\n")
main()           
