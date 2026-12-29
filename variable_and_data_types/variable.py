# Level >>>>>>>> Simple 
# 1.Create a variable named name and store your name in it. Print the variable.
# name = "Prathamesh"
# print(name)

# 2.Create two variables a = 10 and b = 20. Print both variables.
# a=10
# b=20
# print(a)
# print(b)

# 3.Create three variables to store your name, age, and city. Print them together.
# name="prathamesh"
# age=23
# city="pune"
# print(name,age,city)

# 4.Store two numbers in variables and calculate their sum.
# x=123
# y=8689
# sum=x+y
# print(sum)

# 5.Create a variable price = 150. Increase its value by 50 and print the updated price.
# price=150
# price=price+50 
# print(price)

# 6.Create a variable x = 100. Change its value to 200 and print it.
# x=100
# x=200
# print(x)

# 7.Store your first name and last name in two variables. Combine them into one full name.
# first_name ="Prathamesh"
# last_name ="Darwatkar"
# print(first_name,last_name)

# 8.Create variables to store the length and width of a rectangle. Calculate its area.
# length=12
# width=6
# area_of_rectangle=length*width
# print(area_of_rectangle)

# 9.Create a variable containing your age. Print your age after 5 years.
# age=23
# age_after_5_years= age+5
# print(age_after_5_years)

# 10.Create two variables and swap their values without directly assigning new values.
# a=22
# b=33
# c=a
# d=b
# c=b
# d=a
# print(c,d) >>>>>>>>> my way
# a=22    >>>>>>>>>>> chat-gpt ans
# b=33
# c=a
# a=b
# b=c
# print("a=",a)
# print("b=",b)

# Level>>>>>>>>> Moderate
# 1.Create variables for the marks of 5 subjects. Calculate the total marks and average.
# math=95
# phy=96
# chem=83
# bio=75
# geo=88
# total=math+phy+bio+chem+geo
# avg=(total/5)
# print("total=",total)
# print("avg=",avg)

# 2.Create a variable containing an amount. Calculate 18% GST on that amount and print the final price.
# x=100000
# GST=(18/100)*100000
# final_price=GST+x
# print(final_price)

# 3.Store a temperature in Celsius and convert it into Fahrenheit.
# temp_in_cel=25
# temp_in_far=25*(9/5)+32
# print(temp_in_far)

# 4.Create variables for an employee's basic salary, HRA, and DA. Calculate the total salary.
# Employee=600000
# HRA=1500000
# DA=2500000
# total_sallery=Employee+HRA+DA
# print(total_sallery)

# 5.Store a number in a variable. Extract and print its last digit without converting it into a string.
# xyz=12345673
# last_digit= xyz%10
# print("last_digit=",last_digit)

# 6.Create a variable containing a three-digit number. Calculate the sum of its digits.
# N=123
# a=(N//100)%10
# b=(N//10)%10
# c=N%10
# sum=a+b+c
# print(sum)

# 7.Store a distance in kilometres and convert it into metres and centimetres.
# distance=10
# meter=distance*1000
# centimetres=meter*100
# print("meter=",meter)
# print("centimetres=",centimetres)

# 8.Create two variables containing integer values. Swap their values using Python's tuple unpacking.
# a=1
# b=2
# a,b=b,a
# print("a=",a)
# print("b=",b)

# 9.Store a person's name and age. Print a formatted sentence using an f-string.
# name="padyy"
# age=23
# print(f"My name is {name} and i am {age} years old")

# 10.Create variables for a product's original price and discount percentage. Calculate the final selling price.
# price=20000
# discount=8/100
# selling_price=price-(discount*price)
# print(selling_price)

# Level >>>>>>>>> Advance
# 1.What will be the output? Explain why. a = 10; b = a; a = 20; print(a, b)
# a=10
# b=a
# a=20
# print("a=",a,"b=",b)
# becuase swapping is happend here.

# 2.What is the difference between mutable and immutable objects? Demonstrate using variables and lists.
# Mutable type 
# a=[1,2,3,4]
# a.append(5)
# print(a)

# immutable type
# b=10
# b=25
# print(b)

# 3.Predict the output and explain why: a = [1, 2, 3]; b = a; b.append(4); print(a)
# a=[1,2,3]
# b=a
# b.append(4)
# print(a)     

# 4.What is the difference between == and is in Python? Demonstrate using variables.
# a=[1,2]
# b=[1,2]
# print(a==b) #output is true bcs it is comparison operator anc comparse the value 
# print(a is b) #out put is false bcs it compares the var and its val

# a=[1,2]
# b=a
# print(a==b)
# print(a is b)
 
# 5.Explain variable scope using local and global variables. Write a program demonstrating both.



# 6.What will happen when you execute this code? Explain your answer: x = 10; x = "Python"; print(x)
# x=10
# x="python"
# print(x)
# 7.Create two variables referring to the same list. Modify one variable and explain why the other variable also reflects the change.
# a=[1,2,3]
# b=a
# b[0]=0
# print(a)
# print(b)

# 8.Explain the difference betwesen shallow copy and deep copy using nested lists.


# 9.What is variable shadowing? Demonstrate how a local variable can have the same name as a global variable.


# 10.What is the difference between del x, x = None, and reassigning x to another value? Demonstrate with an example.








# MUTABLES AND IMMUTABLES
# MUTABLES >>>>>>> SET , DICTIONARY, LIST, BYTEARRAY
# IMMUTABLES >>>>> STRING, INTEGER, FLOAT, BOOLEAN, TUPLE