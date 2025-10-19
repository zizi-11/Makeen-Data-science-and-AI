"""
lis = [1, 2, 3, 4]
newLis = list(lis) #the function LIST is to list copy the variable we choose 
lis.append(5)
newLis.append(6)
print(newLis)

#__________________________
#SLICING
lis = [1,3,4,5,6,7,8]
newLis = lis[2:]
print(newLis)


#__________________________

lis = []
while True:
    inputStr = input("Enter a value or 'q' to exit : ")
    
    if inputStr.isdigit():
        lis.append(int(inputStr))
        
    elif inputStr[0] == '-' and inputStr.isdigit(): #if the value is == - then it will be reversed to integer, if not - and have other caracaters then it'll keep them as string 
        lis.append(int(inputStr[1:])*-1)
        
    elif inputStr == 'q':
        break
    else:
        lis.append(inputStr)
print(lis)


#____________________________
#PRACTICE ON CODESHARE 

positive = []
negative = []

while True:
    inputInt = input("Enter the number : ")
    if inputInt == "q":
        break
    
    else:
        inputInt = int(inputInt)
    if inputInt >= 0:
        positive.append(inputInt)
    else:
            negative.append(inputInt)
print(positive, negative)  #VERY IMPORTANT

#other solution
positive = []
negative = []

while True:
    inputnum = input("Enter a number : ")
    
    if inputnum == "q":
        break
    if inputnum.isdigit():
        inputnum = int(inputnum)
        positive.append(inputnum)
    elif inputnum[0] == "-":
        inputnum = int(inputnum[1:])*-1
        negative.append(inputnum)
print(positive, negative)
"""
#________________________________________

num = []
while True:
    inputnum = input("Enter a number or done : ")
    if inputnum == "done":
        break
    elif inputnum.isdigit():
       num.append(int(inputnum))
       
else:
        num.append(int(inputnum))
print(sum(num))


num = []
while True:
    inputnum = input("Enter a number or done : ")
    if inputnum == "done":
        break
    elif inputnum.isdigit():
           num.append(int(inputnum))
           elif inputnum != int(inputnum):
           num.append(inputnum)
    else:
        num.append(int(inputnum))
        print(sum(num)) 
#_____________________
        numbers=[]
while True:
    num=input("enter number or done:")
    if num=="done":
     break
    elif num.isdigit():
      numbers.append(int(num))
      
    elif num[0]=="-":
      num=int(num[1:])*-1 
      numbers.append(num)
     
print(sum(numbers))  

