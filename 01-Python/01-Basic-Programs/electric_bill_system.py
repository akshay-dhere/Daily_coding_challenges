name = str(input("Enter your name : "))
address = str(input("enter your city : "))
unit = int(input("Enter units : "))

charges = 100

if(unit < 0):
    print("Invalid units")
elif (unit >= 0 and unit <= 100) :
    unit = (unit * 5)  + charges
elif(unit >= 101 and unit <= 200):
    unit = (100 * 5) + ((unit-100) * 7) + charges
elif(unit >= 201 and unit <= 300):
    unit = (100 * 5) + (100 * 7) + ((unit - 200) *10) + charges
else:
    unit =(100 * 5) + (100 * 7) + (100 *10) + ((unit - 300) * 15) + charges

final_unit = unit 

print("your name is : ",name)
print("your city : ",address)
print("your electric bill is : ",final_unit)