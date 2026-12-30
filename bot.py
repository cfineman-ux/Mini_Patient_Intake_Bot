
from datetime import datetime, date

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
            parsed_data = datetime.strptime(user_input.strip(), "%m-%d-%Y")

            # birthday should not be ahead of today's date
            if parsed_data > datetime.now():
                raise ValueError()
            
            return parsed_data
        except ValueError:
            print(f"Please enter a valid date in the format MM-DD-YYY.")
            
            
# show summary
def show_summary(dictionary, name):
    print("----------------------------")
    print(f"Summary for patient: {name}")
    print("----------------------------")
    print(f"1. Name: {name}")
    num = 2
    for item in dictionary[name]:
        if item != "summary":
            print(f"{num}. {item}: {dictionary[name][item]}")
            num +=1
    print("----------------------------")

# check summary - ask patient too verify their summary is correct
def check_summary(dictionary, patient):
    show_summary(dictionary, patient)

    summary = check_yes_no("Is the summary above correct? y/n")
    incorrect_num = None
    if summary == "Yes":
        dictionary[patient]["summary"] = "patient approved"
        print("----------------------------")
        print("Thank you for you responses.")
        print("----------------------------")
        return "approved"
    else:
        dictionary[patient]["summary"] = "needs review"

        # Ask which number is wrong
        # ex: 1,2
        total_lines = 0
        for x in dictionary[patient]:
            total_lines += 1
        incorrect_num = check_int("Enter the/a number that is incorect", 1, total_lines)
        return incorrect_num

patients = {}
class Question:
    def __init__(self, dictionary):
        self.dictionary = dictionary


# 1) NAME 
name = check_string("What is your name?", "Please enter your name: ")
patients[name] = {} 

# 2) DOB
dob = check_date("Enter your date of birth (MM-DD-YYYY)")
patients[name]["dob"] = dob

# 3) SYMPTOM
symptom = check_string("What is your main symptom(s)?", "Please enter your main symptom: ")
patients[name]["symptom(s)"] = symptom

# 4) START DATE
try:
    start_date = check_date("When did you symptom(s) begin (MM-DD-YYYY)")
    if start_date < dob:
        raise ValueError
except ValueError:
    print("Error: symptoms start date is before d.o.b. Please try again.")    

patients[name]["symptom(s)_start_date"] = start_date

# 5) PAIN
pain = check_int("Rate your pain from 0-10 (10 being most painful)", 0, 10)
patients[name]["pain"] = pain 

# 6) TAKE MED?
takes_med = check_yes_no("Do you take any medications? y/n")
patients[name]["takes_medicine"] = takes_med

# 7) MEDICATIONS
if takes_med == "Yes":
    medications = check_string("List the medications you take", "Please list the medications you take: ")
    patients[name]["medications"] = medications
else:
    patients[name]["medications"] = "N/A"

# 8) HAS ALLERGIES?
has_allergies = check_yes_no("Do you have any allergies? y/n")
patients[name]["has_allergies"] = has_allergies

# 9) ALLERGIES
if has_allergies == "Yes":
    # Ask & Check
    allergies = check_string("List your allergies", "Please list your allergies: ")
    patients[name]["allergies"] = allergies
else:
    patients[name]["allergies"] = "N/A"


# CORRECTNESS
incorrect_num = check_summary(patients, name)
# CORRECTIONS
while incorrect_num != "approved":
    # name
    if incorrect_num == 1:
        prev_name = name
        name = check_string("What is your name?", "Please enter your name: ")
        patients[name] = patients.pop(prev_name)
        incorrect_num = check_summary(patients, name)
    # dov
    if incorrect_num == 2:
        dob = check_date("Enter your date of birth (MM-DD-YYYY)")
        patients[name]["dob"] = dob
        incorrect_num = check_summary(patients, name)
    # symptoms
    elif incorrect_num == 3:
        symptom = check_string("What is your main symptom(s)?", "Please enter your main symptom: ")
        patients[name]["symptom(s)"] = symptom
        incorrect_num = check_summary(patients, name)
    # symptoms start date
    elif incorrect_num == 4:
        start_date = check_date("When did your symptom(s) begin? (MM-DD-YYYY): ")
        patients[name]["symptom(s)_start_date"] = start_date
        incorrect_num = check_summary(patients, name)
    # pain
    elif incorrect_num == 5:
        pain = check_int("Rate your pain from 0-10 (10 being most painful)", 0, 10)
        patients[name]["pain"] = pain 
        incorrect_num = check_summary(patients, name)
    # takes medicine?
    elif incorrect_num == 6 or incorrect_num == 7:
        takes_med = check_yes_no("Do you take any medications? y/n")
        patients[name]["takes_medicine"] = takes_med

        # medicine
        if takes_med == "Yes":
            medications = check_string("List the medications you take", "Please list the medications you take: ")
            patients[name]["medications"] = medications
        else:
            patients[name]["medications"] = "N/A"
        incorrect_num = check_summary(patients, name)
    # has allergies?
    elif incorrect_num == 8 or incorrect_num == 9:
        has_allergies = check_yes_no("Do you have any allergies? y/n")
        patients[name]["has_allergies"] = has_allergies

        # allergies
        if has_allergies == "Yes":
            allergies = check_string("List your allergies", "Please list your allergies: ")
            patients[name]["allergies"] = allergies
        else:
            patients[name]["allergies"] = "N/A"
        incorrect_num = check_summary(patients, name)

show_summary(patients, name)


