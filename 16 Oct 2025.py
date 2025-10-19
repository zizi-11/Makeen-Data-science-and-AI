
"""
def main(y):
    result = cubeVolume(y)
    return result

def cubeVolume(sideLength):
    return sideLength * sideLength * sideLength

x = int(input("Enter the side lenght :"))
print(main(x))
# result is local variable to the main only

"""

#__________________________________________________________________________________________
"""
def main():
    sideLength = 2
    result = cubeVolume(sideLength)
    return sideLength

def cubeVolume(sideLength):
    return sideLength * sideLength * sideLength
print(main())
"""
#________________________________________________________________________________________
"""
balance = 10000    # A global variable
def withdraw(amount) :
    # This function intends to access the 
    # global ‘balance’ variable and deduct the amount
    global balance
    if balance >= amount :
        balance = balance - amount

withdraw(350)
print('balance after withdraw = ', balance)

def deposit(amount):
    global balance
    balance += amount # balance = balance + amount
    def check(): # check it works like if we use print balance, same use
        global balance
        return balance

deposit(500)
withdraw(200)
print(balance)
print('balance after deposit and withdraw = ', balance)
#________________________________________________________________________________________
#LISTS :
aa = "snacks"
foodList = ["Cookies" , "Oats", "Pasta", "Burger", aa]
numbers = [1,2,3,4,5]
contact = ["23232323", "45454545"]
total = len(foodList)

mixList = ["cookies", "Oats", 3, 5, "45454545"]

print(mixList)
print(len(mixList)) # number of elements in mixList list
print(len(foodList))

for i in range (total):
    print( total , foodList[2]) #العنصر رقم 2 في اللستة هو الي بيتكرر 5 مرات حسب I

#_________________________________________________________________________________________
numbers = [2, 4, -2, 20, 4]
maxm = numbers[0]
for k in numbers:
    if maxm < k:
        maxm = k
print(maxm)
#اذا اريد العكس ابدل الاشارة فقط

#__________________________________________________________________________

numbers = [3, 2, 5, 6]
for i in range(len(numbers)):
    if numbers [i] %2 == 0 :
        print(numbers[i], "The number is even")
    else:
        print(numbers[i], "The number is odd ")

#_________________________________________________________________________
numbers = []
newNo = 0

while True:
    newNo = input("Enter the number or 'q' to quit : ")
    if newNo == "q":
        break
    if newNo.isdigit():
        newNo = int(newNo)
        numbers.append(newNo)
    else:
        numbers.append(newNo)
print(("The list of numbers is : ", numbers))

#_______________________________________________________________________________________
#INSERT 
newList = ["Zainab", 2, "Aya"]
newList.insert(2, "4")
print(newList)

#_______________________________________________________________________________________
#FIND INDEX
friends = ["Harry", "Alex", "Pablo", "Emily"]
if "Emily" in friends:
    n = friends.index("Emily")
    print(n)
friends.pop()
print(friends)
#_______________________________________________________________________________________
oldFriends = ["Harry", "Alex", "Pablo", "Emily"]
newFriends = ["Aya", "Sara", "Huda"]
allFriends = oldFriends + newFriends
print(allFriends)

#_______________________________________________________________________________________
#DUPLICATE LIST
lis = [1, 2, 3]
newLis = lis * 100
print(newLis)
"""
#______________________________________________________________________________________
#SUM, MAX, MIN
lis = [1, 2, 3]
print(max(lis))
print(min(lis))
print(sum(lis))
