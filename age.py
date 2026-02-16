from datetime import datetime, date

dob_input = input("Please enter date of birth (DD-MM-YYYY): ")
dob = datetime.strptime(dob_input, "%d-%m-%Y").date()
today = date.today()

age = today.year - dob.year  # Raw age, without months or days

if (today.month, today.day) < (dob.month, dob.day):  # Exception with months and days
    age -= 1

print("Age:", age)
