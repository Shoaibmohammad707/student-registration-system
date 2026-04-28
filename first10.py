import json
student_data = []
while(True):

    print("1.Registration")
    print("2.view records")
    print("3.exit")

    choice=int(input("Please select any option = "))

    if choice == 1:
 
        records = {}

        records["id"] = input("Please enter student id: ")
        records["name"] = input("Please enter student name: ")
        records["address"] = input("Please enter student address: ")

        records["qualification"] = []

        choice = "yes"

        while choice == "yes":
            qualification_name = input("Please enter qualification : ")
            passing_year = input("Please enter passing year: ")

            qualification = {
                "qualification_name": qualification_name,
                "passing_year": passing_year
            }

            records["qualification"].append(qualification)

            choice = input("add more qualificationo yes/no: ")

        student_data.append(records)

    elif choice == 2:
        print(json.dumps(student_data,indent=4))
    elif choice == 3:
        print("Thank you")
        break
    else:
        print("invalid option")           
    
            







     


           


