#Question 1 :
name = input("Enter your name : ")
age = int(input(("Enter your age : ")))

print(f"Hello {name}, you are {age} Years old.")

#_____________________________________________________________________________________
#Question 2 
first = int(input("Please enter the first number : "))
second = int(input("Please enter the second number : "))
print(first + second )

#_____________________________________________________________________________________
#Question 3
first = int(input("Please enter a number : "))
second = int(input("Please enter the second number : "))
compare = first > second
print(compare)
print("The first number is greater", compare)

#_____________________________________________________________________________________
#Question 4
nationality = str(input("Please enter your nationality : "))
age = int(input("Please enter your age : "))

correctName = "Omani" 
correctAge = 18

if nationality == "Omani" and age >= 18 :
    print("You are eligible to vote ")
else:
    print("You are not eligible to vote ")
#______________________________________________________________________________________
#Question 5
inp = int(input("Please enter the number : "))
if inp < 0 :
    print("The number is negative ")
else:
    print("The number is positive ")

#_______________________________________________________________________________________
#Question 6
 
x = int(input("Please enter the number : "))
if x >= 0:
    print("The number is positive")
    if x % 2 == 0:
        print("and it is Even number")
    else:
        print("odd number")
else:
    print("The number is negative")

#______________________________________________________________________________________
#Question 7
mark = int(input("Enter the mark : "))
if mark >= 90:
    print("Excellent")
elif mark >= 70 and mark <=90: 
        print("Good")
elif mark >= 50 and mark <=70:
        print("Pass")
else:
    print("Fail")

#_____________________________________________________________________________________
#Question 8
age = int(input("Enter your age : "))
licen = str(input("Do you have a driving licen ? : "))
licenn = "Yes" or "No"

if age >= 18 and licen == "Yes" :
    print("You can drive")
elif age>= 18 and licen != "No" :
    print("You need a driving licen")
else:
    print("You are too younge to drive")

#_____________________________________________________________________________________
#Question 9
number = 0

while number < 5 :
    number = number + 1
    print(number)

#______________________________________________________________________________________
#Question 10
number = int(input("Enter the number : "))
count = 1 #cux we started from 1 not 0 
while count <= number:
    if count % 2 == 0:
        print(count)
    count = count+1

