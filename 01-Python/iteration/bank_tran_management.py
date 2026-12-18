balance = int(input("Enter your balance : "))


result = 0
resultt = 0 
failed = 0
success = 0

if balance <= 0:
    print("Please enter valid balance ")
else: 
    
    n = int(input("Enter no of transection : "))
    for i in range(n):
        transection = int(input("Enter transection amount : "))
        typee = int(input("enter type withdraw / deposit (0/1) : "))
        if transection > 0: 
            if typee == 0:
                if balance >= transection:
                    balance = balance - transection
                    result += transection
                    success += 1
                else:
                    failed += 1
                    print("faild")
            elif typee == 1:
                balance = balance + transection
                resultt += transection
                success += 1
            else:
                failed += 1
                print("Please choose correct no ")
        else:
            failed += 1
            print("enter valid amount ")
    print("-----transection is complete -----")   
    print("total withdrawl is : ",result)
    print("total deposit is : ",resultt)
    print("total failed transection is  : ",failed)
    print("total success transection is : ",success)
    print("total remaning balance is : ",balance)




