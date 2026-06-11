
# Write a program to checkif a number is positive.




# a=int(input("enter a number"))

# if a>0:
#     print(f"{a} is positive")
# else:
#     print(f"{a} is negative")
 # 2. Check the number is even

# a=int(input("enter a number"))

# if a%2==0:
#     print(f"{a} is a even number")
# else:
#     print(f"{a} is not a even number ")
# 3. Find the largest of 3 numbers
#  
# a,b,c=map(int, input("enter  three numbers").split(","))
# print(a,b,c)
# if a>b and a>c:
#     print(f"{a} is a largest number")
# elif b>a and b>c:
#     print(f"{b} is a largest number")
# else:
#     print(f"{c} is a largest number")
#4. Write a code that take a user input marks . If marks is greater than 75 then print out "Distingctin" , if marks less than 40 then(fail)

# a=int(input("enter marks"))
# if a<=100 and  a>=75:
#     print(f"Distingction")
# elif a<=74 and a>=60:
#     print(f"first class")
# elif a<=60 and a>=33:
#     print(f"second class")
# elif a>100:
#     print(f"enter marks are invalid")
# else:
#     print("fail")
# 
# a=int(input("enter a number"))
# b=5
# if a<=5:
#     print(f"smaller number")
# else:
#     print(f"greater number")
# 
# for i in range(1,21):
#     if i%2==0:
#         print(i)
# sum = 0
# for i in range(1,11):
#     sum = sum + i
#     print(sum)
# for i in range(1,11):
#     print(f"{5} x {i} ={5*i}")
# count=0
# for i in range(1,31):
#     if i%3==0:
#         count=count+1
# print(count)
# a=0
# while a<21:
#     if a%2==0:
#         print(a)
#     a=a+1
# a=0
# while a<11:
#     print(f"{5} x {a} = {5*a}")
       
#     a=a+1
# a=0
# count=0
# while a<21:
#     a=a+1
#     if a%2==0:
#         count=count+1
# print(count)
# for i in range(1,11):
#     print(i)
#     if i==5:
#         break
# for i in range(1,11):
#     if i%7==0:
#         print(i)
#         
# for i in range(0,11):
#     if i==5:
#         continue
#     print(i)
# for i in range(1,21):
#     if i%2==0:
#         continue
#     print(i)
# 
for i in range(0,31):

    if i%3!=0:
        print(i)
        continue