#ATM
def hello():
print("Welcome to HBL")


cardins=input("Insert your card! \n1. Inserted \n2. Card Issue:")
if cardins=="1":
    print("Welcome to ATM")
    pin=input("Insert your pin:")
    if pin=="1234":
        user="Rafay"
        atype=int(input("\n1.Current \n2.Saving \n3.Default:\n"))
        if atype==1:
            print("Dear {user} proceeeding for current account!")
            balanc-10000
            option=int(input("Select Any Option: \n1. Fast Cash \n2. Cash Withdrawal \n3. Balance inquiry"))
            if option==1:
                fastcash=input("Withdraw an amount from below: \n1:5000 \n2:10000:")
                if fastcash=="1":
                    balance=balance-5000
                    print(f"Dear {user},your Remaining Balance is {balance}\n")
        elif fastcash=="2":
            balance=balance-10000
            print(f"Dear{user}, your remaining is {balance} \n")
            
        else:
                print("Invalid selecton!")
            
            
    elif option==2:
            cashwith=int(input("Enter an amount you want to withdrawal in multiples of 500:"))
            if cashwith % 500==0 and cashwith<=balance:
                balance=balance-cashwith
                print(f"Dear {user}, Have your Rs.{cashwith}, and your current balance is Rs.{balance}")
                
            else:
               print("")
             else:
               print(f"Dear {user}, our current balance is {balance}")
          elif atye==2
           print("")
            
        else:    
           print("")
    elif pin=="0000":
         user="Umer"
    else:
         print("Invalid Pin")
         
else:
    print("Returning your card!")