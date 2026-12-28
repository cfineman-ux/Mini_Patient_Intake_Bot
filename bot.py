
import math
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
def check_int(question:str):

    while True:
        user_input = input(f"{question}: ")
        try:
            user_input = int(user_input)
            # make sure number is positive
            math.sqrt(user_input)
            return user_input
        except ValueError:
            print("Please enter a valid whole number.")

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
# 1) Ask & Check
name = check_string("What is your name?", "Please enter your name: ")
# 2) Save
patients[name] = {} 

# AGE
# 1) Ask & Check
age = check_int("Enter your age (number)")
# 2) Save
patients[name]["age"] = age


# SYMPTOM
# 1) Ask & Check
symptom = check_string("What is your main symptom(s)?", "Please enter your main symptom: ")
# 2) Save
patients[name]["symptom(s)"] = symptom

# START DATE
# 1) Ask & Check
start_date = check_int("How many days ago did you notice the symtom(s)?")
# 2) Save
patients[name]["symptoms_start_date"] = start_date

# PAIN
# 1) Ask & Check
pain = check_int("Rate your pain from 1-10 (10 being most painful)")
# 2) Save
patients[name]["pain"] = pain 

# TAKE MED?
# 1) Ask & Check
takes_med = check_yes_no("Do you take any medications? y/n")
# 2) Save
patients[name]["takes_medicine"] = takes_med

# MEDICATIONS
if takes_med == "Yes":
    # Ask & Check
    medications = check_string("List the medications you take", "Please list the medications you take.")
    patients[name]["medications"] = medications
# ALLERGIES?
# 1) Ask & Check
has_allergies = check_yes_no("Do you have any allergies? y/n")
# 2) Save
patients[name]["has_allergies"] = has_allergies

# ALLERGIES
if has_allergies == "Yes":
    # Ask & Check
    allergies = check_string("List your allergies", "Please list your allergies: ")
    patients[name]["allergies"] = allergies

# print summary
show_summary(patients, name)

# CORRECTNESS
review = check_yes_no("Is the summary above correct? y/n")
