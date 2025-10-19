#hour1 = int(input("Enter the first hour : "))
#minut1 = int(input("Enter the minuts : " ))

#hour2 = int(input("Enter the second hour : "))
#minut2 = int(input("Enter the minuts : " ))

#if hour1 < hour2 :
    #_____________________________________________________________________________________________________

#hour1 = input("Enter first time : ")("%H:%M")
#hour2 = input("Enter second time : ")("%H:%H")

#if hour1 < hour2 :
 #   print("Time 1 comes first")
#elif hour1 > hour2 :
 #   print("Time 2 comes first ")
#else :
 #   print("The time is the same")
 #_______________________________________________________________________________________________________
 
#time1 = input("Enter first time : ")("%H:%M")
#time2 = input("Enter second time : ")("%H:%M")

#result = text.split()
#print(result) 
#_______________________________________________________________________________________________________
 
#flag = False
#age = 20
#print(age == 20)
#print(age != 20)

#if flag:
 #   print("The flag is true ")
    
#else:
  #  print("The flag is False")
    
#_________________________________________________________________________________________________________
#grade = 85

#flag = grade > 95
#print(flag)

#if flag:
 #   print("You are excellent ")
#elif grade > 80:
 #   print("You did very good ")
#elif grade > 70:
 #   print("You did good ")
#elif grade == 65:
 #   print("You pass ") 
#else:
   # print("You need more work")
#   ____________________________________________________________________________________________________  
#f = True == 1
#print(f)
#a = False == 0
#print(a)
#________________________________________________________________________________________________________

#temp = input("Please enter the temp of your liquid : ")

#if temp>0 and temp<100:
 #   print("The water is liquid ")
    
#elif temp<=0 or temp>=100:
   # print(" Not liquid ")
    
#flag = False
#print(flag == False ) #so important

#flag1 = False
#print(flag1 == False )
#print(not flag1)

#Loop
#counter = 40
#while counter < 100:
 #   print("Hello world")
  #  counter = counter + 1
  #____________________________________________________________________________________________________________
  
#balance = 10000
#target = 20000
#rate = 5/100
#year = 0

#while balance < target :
   # interest = balance * rate
  #  balance = balance + interest
 #   year = year + 1
#print(year)
    #_____________________________________________________________________________________________________
salary = 0.0
total = 0.0
count = 0.0

while salary >= 0.0:
    salary = (float(input("Enter the salary : or - 1 : ")))
if salary <= 0.0 :
    total = total * salary
    count = count + 1
print("Finish ")

salaryy = 0.0
totall = 0.0
countt = 0.0

while salary >= 0.0:
    salary = (float(input("Enter the salary : or - 1 : ")))
if salary <= 0.0:
    totall = total * salaryy
    countt = countt + 1
print("Finished") 

    #______________________________________________________________________________________________________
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
        op = input("Enter the statement operator or q to stop : " )
        
#print("Addition : ", number1 + number2)
#print("Subtraction : ", number1 - number2)
#print("Division : ", number1 / number2)
#print("Multiplication : ", number1 * number2)

#while number1 >= 0.0:
 #   if number1 
  #  print(print, "this is addition " )
    
    
firstNumber= float(input ("please enter the first number:  "))
secandNumber=float(input ("please enter the first number:  "))
operator= input("please enter the operator or q to stop  ")



while operator!="q":
    
    
    if operator== "-":
            print(firstNumber - secandNumber)
    elif operator== "+":
        print(firstNumber + secandNumber)
    elif operator== "*":
        print(firstNumber * secandNumber)
        
    firstNumber= float(input ("please enter the first number:  "))
    secandNumber=float(input ("please enter the first number:  "))
    operator= input("please enter the operator or q to stop  ")
