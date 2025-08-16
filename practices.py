balance=int(input("your balance is: "))
option=0
while  option!=4:
    option=int(input("chose a number between 1-4"))
    if option==1:
        print(f"your balance is {balance}")
    elif option==2:
        deposit=int(input("how much money you want to deposit?: "))
        balance= balance+deposit
        print(f"your new balance is: {balance}")
    elif option==3:
        withdraw=int(input("how much money you want to withdraw?: "))
        balance=balance-withdraw
        print(f"your new balance is: {balance}")
    elif option==4:
        print("you chose to exit")
    else:
        print("invalid option")
    
print("bye")
        
    
