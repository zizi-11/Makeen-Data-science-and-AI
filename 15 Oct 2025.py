"""
name = "Zainab"
for x in name:
    print(x) #item should be different than container (item = x ) (container = name )

total = 0 
for x in range(5): #x is automated to be 0 , range is the number of loops
    print(x) 
    print("Zaza")
    total = total + 10
    print(total)
_____________________________________________________________________________________

total = 0    
namee = input("Enter your name : ") 
n = len(namee) #To automatically  calculate the length of the input 
for i in range(n):
    print(i, namee[i])
#_____________________________________________________________________________________
for i in range(10, 0 , -2): #10 is start , then 0 is where to stop, -2 is the function 
    print(i)
#____________________________________________________________________________________

balance = 10000
years = 5
rate = 0.05
for i in range(1,years+1):
    balance = balance + (balance * rate)
    print(i, balance )
    
  #___________________________________________________________________________________  

salary = 3000
years = int(input("Enter the years : "))
rate = 0.08
for i in range(1, years+1):
    salary = salary + (salary * rate)
    print(i, salary)

#_______________________________________________________________________________________

for i in "Zainab":
    print(i, end="")
print("and I love chai too")
print("since 6 years")
print("My mom said I'm addicted to it", end="")
print(19) #order of prints is very important

#______________________________________________________________________________________
#Nested loop

for i in range(1,5):
    #print(i ** 1)
    #print(i ** 2)
    #print(i ** 3)
    #print(i ** 4)
    
        for j in range(1,4):
            print( i ** j, end="")
       print()


for i in range(4):
    for j in range(3):
        print("*", end="")
    print()
    
for i in range(3):
    for j in range(4):
        print("*", end="")
    print()

#____________________________________________________________________________________________

Practice 
for i in range (3):
    for j in range(5):
        if i %2== j %2:
            print("*", end="")
        else:
            print("-", end="")
    print()

#___________________________________________________________________________________________

for i in range(4):
    for j in range(i + 1):
            print("*", end="")
    print()

#___________________________________________________________________________________________

for i in range(4):
    for j in range(4 - i - 1):
        print("*", end="")
    
    for m in range(i - 1 ):
        print("*", end="")
    print()    
#HOMEWORK
#________________________________________________________________________________________
#FUNCTIONS :

def cubeVol(length):
    volume = length ** 3
    return volume

l = float(input("Enter the length of the cube : "))
cubeVol = cubeVol(l)
print(cubeVol)

#________________________________________________________________________________________

def factorial(n):
    result = 1
    for i in range(1,n+1):
        result *= i
    return result
num = int(input("Enter the number : "))
print("factorial:", factorial(num))
"""
#_________________________________________________________________________________

for i in range(4):
    for j in range(4-i-1):
        print(" ", end="")
    for m in range(i+1):
        print("*", end="")
    print()
print()
#reversed stars

#__________________________________________________________________________________
