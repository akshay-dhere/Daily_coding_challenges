
salary = int(input("Enter salary : "))
experience = int(input("enter experience : "))

exp_1_bonus = salary
exp_2_3_bonus = ((salary / 100)*5) + salary
exp_4_5_bonus = ((salary / 100)*10) + salary
exp_6_bonus = ((salary / 100)*15) + salary

if (experience ==1 or experience == 0 ):
    print("Your salary is: ",exp_1_bonus)
elif(experience > 1 and experience < 4):
    print("Your salary is: ",exp_2_3_bonus)
elif(experience > 3 and experience < 6):
    print("Your salary is: ",exp_4_5_bonus)
else:
    print("Your salary is: ",exp_6_bonus)