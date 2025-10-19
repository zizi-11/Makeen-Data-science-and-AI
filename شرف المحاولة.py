""
name = input("Please enter your name : ")
age = int(input("Please enter your age : "))
left = 18 - age

if age >= 18 :
    print("Wlcome to the system ")
else:
    print(f"You have {left} years left until you reach 18")

    
pin = int(input("Please enter the PIN number which includes 4 numbers :"))
correcterPin = "1234"
pinLen = len(pin)
attempts : int(3)

checkBalance = 0
correctedBalance = int(100)

deposetMoney = 0
correctedDeposet = 0

withdrawMoney = 0

if pin == correctedPin:
    print("Chose your service : ")




while pin < attempts:
    if pin == pinLen:
        print("Choose the service :")
        if pin is True:
            print(checkBalance or deposetMoney or withDrawMoney or exit)
            if checkBalance = correctedBalance
            print("You will check your balance now")
            elif deposetMoney = correctedDeposet:
            print("You chose to deposet money ")
            elif withdrawMoney 
            print(correctedBalance - withdrawMoney)
            print("You are about to withdraw money from your account")
            else:
                print(exit)
        else:
            print("You can't proceed ")
elif pin < 4 :
    print("Account is blocked, Try again later ")
