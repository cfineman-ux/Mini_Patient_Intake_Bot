

# say hello
print("Hello! This is a practice project. NOT A REAL MEDICAL TOOL.")


patients = {}

name = input("What is your name?: ")
while name == "":
    name = input("Please enter a valid name: ")
patients[name] = {} 


age = input("What is your age? (enter a number)")


age_c = False
while age_c == False:
    try:
        age = int(age)
    except ValueError:
        age = input("Please enter a valid age? (enter a number)")
    else:
        age_c = True
        patients[name]["age"] = age

print(patients)

# name = input("What is your name?")
# symptom = input("What is your main symptom?")
# start_date = input("How many days ago did it start? (Enter a number)")
# pain = input("How painful is it on a scale of 1-10?")
# take_med = input("Do you take any medications? y/n")
# medications = input("List the medications you take:")
# have_allergies = input("Do you have any allergies? y/n")
# allergies = input("List the allergies you take:")
# correctness = input("Is this summary correct? y/n")

        