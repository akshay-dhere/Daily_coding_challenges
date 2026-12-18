n = int(input("enter no of employes "))
a = []
total = 0
if n <= 0:
    print("Invalid number ")
else:
    for i in range(n):
        salary= int(input("enter salary "))
        a.append(salary)
        total += salary

    print("----Employe Report -----")
    print("total salary is : ",total)
    print("avg is : ",total/n)
    maximum = max(a)
    minimum = min(a)
    print("maximum is : ",maximum)
    print("minimum is  : ",minimum)

    above = 0

    for i in range(n):
        if a[i] >= 30000:
            above += 1
    print(" total of above 30000 is : ",above)
        