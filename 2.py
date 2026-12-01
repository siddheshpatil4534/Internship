'''a=223
b=1

if a<b:
    print("true")

else:
    print("false")

age=int(input("Enter Age:"))
if age>18:
    print('drive')
elif age==18:
    print('drive')
else:
    print('no')'''



# put this in variable for ignonirng hardcoding 

'''age=int(input("enter age:"))

criteria_age =20 # this is variable


if age>criteria_age:
    print('drive')
elif age==criteria_age:
    print('drive')
else:
    print('no')'''



'''withdrwal=int(input("enter amount:"))
balance=8000
min =5000


if (withdrwal>balance):
    print("invalid")
elif (balance-withdrwal<min):
    print("not")
elif (withdrwal<=0):
    print(" ye garib ")
else:
    print("amnt")'''



'''a = int(input("enter no:"))
b = int(input("enter no:"))
print(f"a = {a}")
print(f"b = {b}")
print("1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Division")
choice = int(input("\nSelect an option: "))
if (choice == 1):
    print(f"Addition = {a+b}")
elif (choice == 2):
    print(f"Subtraction = {a-b}")
elif (choice == 3):
    print(f"Multiplication = {a*b}")
else:
    print(f"Division = {a/b}")
'''




'''balance=40000



print("1.Withdrawl\n 2.Deposit\n 3.Balance\n 4.exit")
choice=int(input("\nSelect an option:"))
if (choice == 1):
    Withdrawl=int(input("enter amount to withdraw"))
    print(f"balance={balance-Withdrawl}")
elif (choice == 2):
    deposit=int(input("enter amount to deposit"))
    print(f"Deposit={balance+deposit}")
elif (choice == 3):
    print(balance)
else:
    print("You are exited")'''


# while loop banking
balance = 40000
isRunning=True

while isRunning:
    print("1.Withdrawl\n 2.Deposit\n 3.Balance\n 4.exit")
    choice = int(input("\nSelect an option:"))
    
    if choice == 1:
        withdrawl = int(input("enter amount to withdraw:"))
        balance -= withdrawl
        print(f"balance={balance}")
    elif choice == 2:
        deposit = int(input("enter amount to deposit:"))
        balance += deposit
        print(f"balance={balance}")
    elif choice == 3:
        print(f"Current Balance: {balance}")
    elif choice == 4:
        print("You are exited")
        break
    else:
        print("Invalid option, please try again.")



