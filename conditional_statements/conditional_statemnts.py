# Write a program to check whether a number is positive, negative or zero.
# num=int(input("Enter the number:"))
# if num ==0:
#     print("num is zero")
# elif num > 0:
#     print("num  is positive")
# else:
#     print("num is negative")

# Write a program to check whether a number is even or odd.
# num=int(input("enter the num:"))
# if num % 2 == 0:
#     print("num is even")
# else:
#     print("num is odd")

# Write a program to check whether a person is eligible to vote (age ≥ 18).
# age =int(input("enter the age of person :"))
# if age >=18:
#     print("Eligible to vote")
# else:
#     print("underage not Eligible to vote")

# Write a program to find the greatest between two numbers.
# num1=int(input("enter the 1st number:"))
# num2=int(input("enter the 2nd number:"))
# if num1 == num2 :
#     print("both are same")
# elif num1 > num2:
#     print("num1 is grater than num2")
# else:
#     print("num2 is grater than num1")

# Write a program to check whether a student has passed or failed (passing marks: 35).
# marks=int(input("enter the student marks:"))
# if marks >=35:
#     print("student is passed")
# else:
#     print("student is failed")


# Write a program to find the greatest among three numbers.
# num1=12
# num2=13
# num3=15
# if num1 >= num2 >= num3:
#     print("num1 is grater than others") 
# elif num2 >= num1 >= num3:
#     print("num2 is grater than others") 
# else:
#      print("num3 is grater than others") # this was method where the values are predefined user not changed them 

# Write a program to check whether a year is a leap year or not.
# year = int(input("enter the year:"))
# if year % 4 ==0 :
#     print("year is leap year")
# elif year %100 !=0:
#     print("year is not leap year")
# elif year % 400 ==  0:
#     print("year is leap year")# jar aapan varshala 4 ne kiva 400 ne bhagoon jar ans = mhanje true aale tr te leap year aaste 
# else:
#     print("year is not leap year")# jar aapn tsch jar 100 ne bhagl aani ans 0 mhnje true ast tevha te leap year naste


# Write a program to create a grading system based on marks (A, B, C, D, Fail).
# marks=int(input("enter marks:"))
# if marks <35:
#     print("student is failed")
# elif 35 <= marks <= 55:
#     print("grade is D")
# elif 55 < marks <= 70:
#     print(" grade is C")
# elif 70 < marks <= 80:
#     print("grade is B")
# elif 80< marks <=100:
#     print("grade  is A")
# else:
#     print("num is incorrect")

# Write a program to check whether a number is divisible by both 5 and 11.
# num=int(input("Enter the num:"))
# if num %5 ==0 and num % 11==0:
#     print("divisible")
# else :
#     print("not divisible")


# Write a program to calculate electricity bills based on units:- First 100 units: ₹5/unit - Next 100 units: ₹7/unit- Above 200 units: ₹10/unit

# units =int(input("enter the unit wich is used:"))
# if units <=100:
#     bill= units*5
#     print(bill)
# elif units <=200:
#     bill = (100*5) + ((units-100)*7)
#     print(bill)
# else :
#     bill = (100*5) +100*7 + ((units - 200)*10)
#     print(bill)







# ATM Withdrawal: Write a program that asks for the account balance and withdrawal amount. Check whether the withdrawal is possible and whether the balance is sufficient.
# balance=int(input("enter the account balance:"))
# withdrawal_amount=int(input("enter withdraawal ammount:"))
# if withdrawal_amount <= balance:
#     print("withdrawal is succesfull ")
# else :
#     print("balance  is insufficient") 


# Triangle Validity: Take three angles as input and check whether they can form a valid triangle.
# triangle=180
# angle1=int(input("enter the val:"))
# angle2=int(input("enter the val:"))
# angle3=int(input("enter the val:"))
# if angle1+angle2+angle3 == triangle:
#     print("we can form valid triangle")
# else:
#     print("values are not valid")

# Income Tax Calculator: Calculate tax based on annual income:- Up to ₹3 lakh: No tax - ₹3–7 lakh: 5% - ₹7–10 lakh: 10% - Above ₹10 lakh: 15%
# annual_income=int(input("enter the annual income:"))
# if annual_income <=300000:
#     print("no tax apply")
# elif annual_income <=700000:
#     tax= annual_income*(5/100)
#     print(tax)
# elif annual_income <=100000:
#     tax=annual_income*(10/100)
#     print(tax)
# else:
#     tax=annual_income*(15/100)
#     print(tax)

# Character Checker: Take a single character as input and check whether it is:- Uppercase alphabet - Lowercase alphabet - Digit - Special character
# ch=input("Enter the ch:")
# if len(ch) != 1:
#     print("Enter the single ch not more than that")
# elif ch >= 'A' and ch <='Z' :
#     print("uppercase letter")
# elif ch >= 'a' and ch <='z':
#     print("lowercase letter")
# elif ch >= '0' and ch <= '9':
#     print("digit")
# else:
#     print("special ch")


# Online Shopping Discount: Calculate the final shopping bill:- Below ₹1,000: No discount - ₹1,000–₹4,999: 10% discount - ₹5,000–₹9,999: 20% discount - ₹10,000 or above: 30% discount
# shopping_ammount=int(input("Enter the ammount:"))
# if shopping_ammount<= 1000:
#     discount=shopping_ammount-(shopping_ammount*0/100)
#     print(f"no discount :{discount}")
# elif shopping_ammount<= 4999:
#     discount=shopping_ammount-(shopping_ammount*10/100)
#     print(f"after 10 per discount :{discount}")
# elif shopping_ammount<=9999:
#     discount=shopping_ammount-(shopping_ammount*20/100)
#     print(f"after 20 per discount :{discount}")
# else:
#     discount=shopping_ammount-(shopping_ammount*30/100)
#     print(f"after 30 per discount :{discount}")