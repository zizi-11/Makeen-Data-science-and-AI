#price = float(input("Enter the price : "))
#discount = price * 0.05
#if price > 200 :
    #print(discount) 
#else:
    #print("No discount")
    #if price <= 10 :
       #print("Take it free")
        
    #else:
       #print("No discount")
       #print("End")
  
  #______________________________________________________________________________________________
  
#discount = "you do not have a discount :"
#price = float(input("Enter the price : "))
#if price > 200 :
    #print("You do have a discount")
    #discount = "you do have a discount"
#else :
    #print("You do not have a discount")
#_________________________________________________________________________________________________
#age = int(input("Enter your age : "))
#sis = int(input("Enter other number : "))
#if age >= sis:
    #print("You are senior")
#else:
    #print("You are still young") # if 2 values are the same it will print the last else/print
#________________________________________________________________________________________________
#name ="Zainab"
#username = input(("Enter the username : "))
#print(username)

#if name.upper() == username.upper():
    #print("You can access ")
    
#else:
    #print("You can't accesee")
    
#_______________________________________________________________________________________________

#height = float(input("Enter the height : "))
#weight = float(input("Enter the weight : "))
#print(weight)
#if weight >= height:
    #print("Obese")
    
#else:
    #print("Healthy")
    #_________________________________________________________________________________________

#from math import sqrt
#x = sqrt(2)
#y = 2.0
#errorRate = 0.0005
#diff =  x * x - y
#if diff < errorRate:
 #   print("sqrt2 x sqrt2 equal 2 please proceed project")
#else:
 #print("you have errpr you cannot do this project")
 
 #____________________________________________________________________________________________
 
#c = float(input("Enter the celsius : "))
#f1 = ((c * 9/5 + 32))
#c1 = ((f*-320*5/9))

#if c==f1:
 #   print("Conversion is perfect")
     
#else:
 #   print("Not successeful")
 
 #_____________________________________________________________________________________________
#x = int(input("Enter a number : "))
#if x >= 0 :
 #    print("The number is positive")
  #   if x % 3 == 0:
   #      print("and divisable by 3")
    # else:
     #   print("but not divisable by 3")
#else:
 #   print("the number is negative")
 #_____________________________________________________________________________________________
 
#x = int(input("Please enter the number : "))
#if x >= 0:
 #   print("The number is pisitive")
  #  if x % 2 == 0:
   #     print("and it is Even number")
    #else:
     #   print("odd number")
#else:
 #   print("The number is negative")
 
 #_____________________________________________________________________________________________
 
#age = int(input("Enter your age : "))
#if age > 18 :
 #   print("You are university student")
#elif age > 6 :
 #   print("You are school student")
#elif age > 3 :
 #   print("You are a toddler")
#else:
 #   print("You are out of range")
#_______________________________________________________________________________________________
    
#age = int(input("Enter your age : "))
#if age > 20 :
 #   print("You have 30% discount")
#elif age < 20 :
 #   print("You have 10% discount")
#else :
 #   print("You dont have any discount")
    #__________________________________________________________________________________________
 
#case1 ==> above 20 ==> 30
#case2 ==> below 20 ==> 0
#case3 ==> equal 20 ==> 10
#case4 ==> equal 25 ==> free

#age = int(input("Enter your age : "))
#if age > 20 :
 #   print("You have a discount 30% ")
    
#elif age == 25 :
 #   print("Take it free ")
    
#elif age == 20 :
  #  print("You have a discount 10% ")
#else:
    #print("you Don't have any discount ")
    #else Don't need a condition ####################################################################
  
from datetime import datetime

time1 = (input("Please enter the first time :"))
time2 = (input("Please enter the second time : "))
diff = "%H:%M"
time11 = datetime.strptime(time1, "%H:%M")
time22 = datetime.strptime(time2, "%H:%M")

if time1 < time2 :
    print(time1, "comes before " , time2)
    
elif time1 > time2 :
    print(time1, "comes before " ,time2)
else:
    print(time1, "and", time2, " the time is the same")
