names = ["Ahmed Ali", "Sara Mohamed"]
emails = ["ahmed@gmail.com", "sara@gmail.com"]
grades = [88.5, 45.0]

for i in enumerate(zip(names, emails, grades), start=1):
    print(i)