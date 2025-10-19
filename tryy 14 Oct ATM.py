correctedPin = "1234"
balance = 100.0
attempts = 0

while attempts < 3:
    pin = input("Enter your PIN : ")
    if pin == correctedPin:
        print("PIN accepted, Welcome to the system.\n")
        break
    else:
        attempts += 1
        print("Incorrect PIN, Try again")
    
else:
    print("Account locked , Try again later")
    exit()
    
while True:
    print("1: Check balance")
    print("2: Deposit Money")
    print("3: Withdraw Money")
    print("4: Exit")
    
    choice = input("Choose an option from 1 - 4 : ")
    if choice == "1":
        print("Your current balance is : {balance} OMR\n")
        
    elif choice == "2":
        amount = float(input("Enter an amount to deposet : "))
        balance = balance + amount
        print(f"Deposet successeful, your balance is : {balance} OMR\n")
    elif choice == "3":
         amount = float(input("Enter amout to withdraw : "))
         if amount <= balance:
             balance -= amount
             print(f"Withdrawal successesful , New balance is : {balance} OMR\n")
         else:
            print("Insufficient balance . \n ")
            
    elif choice == "4":
        print("Thank you for using the ATM ")
        break
else:
    print("Invalid choice, Please try again ")
