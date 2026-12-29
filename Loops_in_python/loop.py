# for loop >>>>>>>>>>>>>>>>>
#Level easy>>

# 1	Write a program to print numbers from 1 to 10 using a for loop.	For loop
# for i in range (1,11,2):
#     print(i)

# 2	Write a program to print numbers from 10 to 1 in reverse order.	Reverse loop
# for n in range(10,0,-1):
#  print(n)

# 3	Write a program to print the multiplication table of a given number.	For loop
# num=int(input("enter the num:"))
# for i in range(1,11):
#     print(f"{num * i}")# 1st method
#     print(f"{num}*{i}={num*i}")#2nd method

# 4	Write a program to calculate the sum of numbers from 1 to N.	Accumulator
# N=int(input("Enter the number:"))
# total=0
# for i in range(1,N+1):
#     total=total+i
# print(total)

# 5	Write a program to print all even numbers between 1 and 50.	Conditional + Loop
# for i in range (1,51):
#     if i%2 ==0:
#         print(i)


# 6	Write a program to print all odd numbers between 1 and 100.
# for i in range(1,101):
#     if i%2!=0:
#         print(i)



#level moderate >>>>>>>>>

# # 1	Write a program to find the factorial of a given number.
# num=int(input("Enter a number:"))
# fact=1
# if num < 0:
#     print ("num is not defiend for fact enetr the num above the 0")
# else:
#     for i in range (1, num+1):
#         fact=fact*i

#     print(fact)

# 2	Write a program to count how many vowels are present in a given string.
# text=("Write ")
# count=0
# for i in text:
#     if i in "aeiouAEIOU":
#         count=count+1
# print("total count of vowels:",(count))

# 3	Write a program to find the largest number in a list without using max().
# list=[1,2,3,4,5]
# largest=list[0]
# for i in list:
#     if i > largest:
#         largest = i
# print(largest)


# 4	Write a program to calculate the sum of all elements in a list without using sum().
# list=[1,2,3,4,5,6,7,8,9,10]
# total=0
# for i in list :
#     total=total+i
# print ("toatl sum :",total)



# 5	Write a program to reverse a string using a for loop without using slicing.
# text=("xyz")
# reverse=""
# for i in text:
#     reverse=i+reverse
# print("reverse text:",reverse)
 

# advance level >>>>>>>>>

# 1   Write a program to find the second-largest element in a list without using sort() or max().
numbers = [10, 20, 40, 30, 50]

largest = float('-inf')
second_largest = float('-inf')

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest:", second_largest)

# 2	Write a program to find all prime numbers between 1 and N.
n = int(input("Enter a number: "))

for num in range(2, n + 1):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num, end=" ")

# 3	Write a program to find duplicate elements in a list.
numbers = [10, 20, 30, 20, 40, 10, 50]

duplicates = []

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Duplicate elements:", duplicates)

# 4	Write a program to count the frequency of each element in a list using a dictionary.
numbers = [10, 20, 10, 30, 20, 10, 40]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)

# 5	Write a program to find all pairs in a list whose sum equals a given target value.
numbers = [2, 4, 3, 5, 7, 8, 1]

target = 9

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):

        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])