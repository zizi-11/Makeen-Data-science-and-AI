
"""
userName = input("Please enter username : ")
passWord = input("Please enter password : ")

correctUser = "admin" 
correctPass = "12345"

if userName == "admin" and passWord == "12345" :
    print("Access granted ")
else:
    print("Access denied ")
"""

# _______________________________________________________________________________________________
"""
number = input("Enter the number : " )
length = len(number)
counter = 0
total = 0

while counter < len(number):
    counter = counter + 1
    total = total + int(number[counter])
    counter = counter + 1 
""" 
"""
or #another method 
number = input("Enter the number : " )
print(number[0])
print(number[1])
print(number[2])
print(number[3])
print(number[4])
total = int(number[0]) + int(number[1]) + int(number[2]) + int(number[3]) + int(number[4])
print(total)
"""
#_________________________________________________________________________________________________________________

"""
number1 = float(input ("Please enter the first number : "))
number2 = float(input ("Please enter the second number : "))
op = input("Enter the statement operator or q to stop : " )

while op != "q":
    if op == "-":
        print(number1 - number2)
    elif op == "+":
        print(number1 + number2)
    elif op == "/":
        print(number1 / number2)
    elif op == "*":
        print(number1 * number2)
        
    number1 = float(input ("Please enter the first number : "))
    number2 = float(input ("Please enter the second number : "))
    op = input("Enter the statement operator or q to stop : ") #should be related to "while"
"""
#_____________________________________________________________________________________________
"""
total = 0.0
inputStr = input("Enter a number or value : ")

while inputStr != "" :
    value = float(inputStr)
    total = total + value
    #print(total)
    inputStr = input("Enter a number or value : ")
print("The total is " , total)
"""
#___________________________________________________________________________________________
"""
inputStr = input("Enter the numbers : ")
count = 0
total = 0

while inputStr != "" :
    value = int(inputStr)
    if value <0 :
        count = count + 1
        total = count + value
    inputStr = input("Enter the numbers : ")
print(count, total)
"""
#____________________________________________________________________________________
'''
num = input("Enter the numbers : ")
largest = int(num)

while num != "" :
    num = input        
        if value > largest :
            largest = value > largest
print("The maximum number is : ", largest)
'''
#___________________________________________________________________________________
"""
inputStr = input("Enter the numbers : ")
count = 0
total = 0

highrstNum = max(inputStr)
while inputStr != "" :
    value = int(inputStr)
    if value :
        total = count + value
    inputStr = input("Enter the numbers : ")
print(f"The highrst number is : {total}")
"""
#______________________________________________________________________________________
'''
inputstr = input("Enter value: ")
largest = 0

while inputstr != "":
    value = int(inputstr)
    if value > largest :
        largest = value
    inputstr = input("Enter value: ")
print(largest) #highest value 
'''
#_________________________________________________________________________________________
'''
inputstr = input("Enter value: ")
i = int(inputstr)
largest = 0

while inputstr != "":
    inputstr = input("Enter value: ")
    if int(inputstr) < i :
        i = int(inputstr)
print("The smallest Nomber is : " , i )
'''
#________________________________________________________________________________________

number = input("Please enter a number : ")
i = int(number)

while number != "" :
    number = input("Please enter a number : ")
    if int(number) == i :
        i = int(number)
print("The number you entered is the same as the previous ")
    else:
        print( i )