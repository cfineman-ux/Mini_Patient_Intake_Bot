
from datetime import datetime

# say hello
print("Hello! This is a practice project. NOT A REAL MEDICAL TOOL.")

# check string
def check_string(question:str, error_msg:str):
    correct = False
    user_input = input(f"{question}: ")

    while not correct:
        if user_input.strip() == "":
            user_input = input(error_msg)
        else:
            correct = True
    return user_input

# check int
def check_int(question:str, beg, end):

    while True:
        user_input = input(f"{question}: ")
        try:
            user_input = int(user_input)

            if user_input < beg or user_input > end:
                raise ValueError
    
            return user_input
    
        except ValueError:
            print(f"Please enter a whole number from {beg}-{end}.")

# check yes/no
def check_yes_no(question:str):
    correct_versions = ["yes", "y", "no", "n"]

    while True:
        user_input = input(f"{question}: ").strip().lower()

        if user_input in correct_versions:
            if user_input in ("y", "yes"):
                answer = "Yes"
            else:
                answer = "No"
            break
        print("Invalid choice. Please enter 'y' or 'n': ")
    return answer

# check valid date 
def check_date(question:str):
    while True:
        try:
            user_input = input(f"{question}: ")
            user_input = datetime.strptime(user_input.strip(), "%m-%d-%Y")
            return user_input
        except ValueError:
            print(f"Please enter a valid date (MMD-DD-YYYY): ")
            
            
# show summary
def show_summary(dictionary, name):
    print("----------------------------")
    print(f"Summary for patient: {name}")
    print("----------------------------")
    num = 1
    for item in dictionary[name]:
        print(f"{num}. {item}: {dictionary[name][item]}")
        num +=1
    print("----------------------------")
        


patients = {}

# NAME 
name = check_string("What is your name?", "Please enter your name: ")
patients[name] = {} 

# DOB
dob = check_date("Enter your date of birth (MM-DD-YYY)")
patients[name]["dob"] = dob

# SYMPTOM
symptom = check_string("What is your main symptom(s)?", "Please enter your main symptom: ")
patients[name]["symptom(s)"] = symptom

# START DATE
start_date = check_int("How many days ago did you notice the symptom(s)?", 0, 50)
patients[name]["symptom(s)_start_date"] = start_date

# PAIN
pain = check_int("Rate your pain from 1-10 (10 being most painful)", 1, 10)
patients[name]["pain"] = pain 

# TAKE MED?
takes_med = check_yes_no("Do you take any medications? y/n")
patients[name]["takes_medicine"] = takes_med

# MEDICATIONS
if takes_med == "Yes":
    medications = check_string("List the medications you take", "Please list the medications you take: ")
    patients[name]["medications"] = medications

# ALLERGIES?
has_allergies = check_yes_no("Do you have any allergies? y/n")
patients[name]["has_allergies"] = has_allergies

# ALLERGIES
if has_allergies == "Yes":
    # Ask & Check
    allergies = check_string("List your allergies", "Please list your allergies: ")
    patients[name]["allergies"] = allergies

# print summary
show_summary(patients, name)

# CORRECTNESS
summary = check_yes_no("Is the summary above correct? y/n")
if summary == "Yes":
    patients[name]["summary"] = "patient approved"
else:
    patients[name]["summary"] = "needs review"

print("Thank you for your responses.")