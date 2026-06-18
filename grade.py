marathi = int(input("Enter Marathi marks: "))
english = int(input("Enter English marks: "))
math = int(input("Enter Math marks: "))
science = int(input("Enter Science marks: "))
social_science = int(input("Enter Social Science marks: "))

total = marathi + english + math + science + social_science
percentage = total / 5

print("Percentage :", percentage)

if percentage >= 75:
    print("Grade : Distinction")
elif percentage >= 60:
    print("Grade : First Class")
elif percentage >= 50:
    print("Grade : Second Class")
elif percentage >= 35:
    print("Grade : Third Class")
else:
    print("Failed")

# Failed subjects
fail=0
if marathi < 35:
    print(" Failed in Marathi")
    fail= +1
if english < 35:
    print(" Failed in English")
    fail = +1
if math < 35:
    print(" Failed in Math")
    fail = +1
if science < 35:
    print(" Failed in Science")
    fail = +1
if social_science < 35:
    print(" Failed in Social Science")
    fail = +1
print("\nFailed in ",fail,"Subjects:")