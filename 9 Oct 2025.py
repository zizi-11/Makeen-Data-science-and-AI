price = 1.2199967
discount = 5
message = "for loyal customers"
#print("The price is: %10.2f and the discount is %%%5d%%%%%% for loyal customers %10s" %(price, discount, message)) #The second % is for formatting the result, 

#price2 = 3.9889889
#print("The price is: %10.2f" %(price2))

greet = "good morning"
capital = "good morning".upper  
#print(capital)

name = "zainab al amri"

lower = name.lower
#print(lower)


center = "zainab alamri".center(60)
#print(center)

title = "cource name is Python"
title = title.replace("cource name is Python", "Welcome to Python") #define the old thing and the updated one 
print(title)


shop = "lulu"
shop = shop.replace("lulu", "Lulu Hypermarket")
shop = shop.upper() # to format any statement we should add it after the method 
#print(shop)

me = "1 2 3 4 5 lets go "
who = me.find("3")
what = me.find('go', 5, 20) #find is only for indix, to know where its located to start from left \ refind starts from the other side RIGHT
#print(who)
#print(what)

#____________________________________________________________________________________________________________


floor = input("Enter the floor number: ")
floor = int(floor)

if floor == 13:
    print("Floor not fount please try again")
    
floor = input("Enter the floor number: ")
floor = int(floor)

if floor > 13:
    actualFloor = floor - 1
elif floor == 13:
    print("Invalid Input")
    
else: actualFloor = floor
print("The actual floor is : ", actualFloor)

#____________________________________________________________________________________________________________


bill = input("Enter the total purchases: ")
bill = float(bill)

if bill > 200:
    discount = bill * .05
    totalBill = bill - discount
else:
    totalBill = bill

print("the bill is: ", totalBill)





