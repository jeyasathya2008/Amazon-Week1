print("===================================")
print(" ML SUMMER SCHOOL 2026")
print(" DAY 1 - BASELINE ASSESSMENT")
print("===================================")

name = input("Enter your name: ")

print("\nHello", name, "!")
print("Let's check your Python basics.\n")

score = 0

# Question 1
print("1. Which language is used for Machine Learning?")
print("A. HTML")
print("B. Python")
print("C. CSS")
print("D. SQL")

ans = input("Your answer: ").upper()

if ans == "B":
    score += 1
    print("Correct!\n")
else:
    print("Incorrect. Correct answer is B.\n")


# Question 2
print("2. Which symbol is used to assign a value?")
print("A. ==")
print("B. =")
print("C. !=")
print("D. +")

ans = input("Your answer: ").upper()

if ans == "B":
    score += 1
    print("Correct!\n")
else:
    print("Incorrect. Correct answer is B.\n")


# Question 3
print("3. What is the output of 10 + 5?")
print("A. 105")
print("B. 15")
print("C. 5")
print("D. 10")

ans = input("Your answer: ").upper()

if ans == "B":
    score += 1
    print("Correct!\n")
else:
    print("Incorrect. Correct answer is B.\n")


# Question 4
print("4. Which data type stores True or False?")
print("A. int")
print("B. str")
print("C. bool")
print("D. float")

ans = input("Your answer: ").upper()

if ans == "C":
    score += 1
    print("Correct!\n")
else:
    print("Incorrect. Correct answer is C.\n")


# Question 5
print("5. Which function displays output?")
print("A. input()")
print("B. print()")
print("C. scan()")
print("D. show()")

ans = input("Your answer: ").upper()

if ans == "B":
    score += 1
    print("Correct!\n")
else:
    print("Incorrect. Correct answer is B.\n")


# Final Result
print("===================================")
print(" BASELINE ASSESSMENT RESULT")
print("===================================")

print("Student Name:", name)
print("Total Questions: 5")
print("Your Score:", score, "/ 5")

percentage = (score / 5) * 100
print("Percentage:", percentage, "%")

print("\nAssessment Completed!")
print("===================================")
