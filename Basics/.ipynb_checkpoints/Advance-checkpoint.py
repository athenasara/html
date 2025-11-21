#Function
# def sum_of_two():
#     a=int(input("Enter number: "))
#     b=int(input("Enter number: "))
#     n=a+b
#     print(n)
# sum_of_two()
# sum_of_two()
# def sum_of_two(a,b):
#     print(a+b)
# sum_of_two(2,3)
# sum_of_two(b=33,a=55)
# sum_of_two("hai","hello")
# x=int(input("Enter number: "))
# y=int(input("Enter number: "))
# sum_of_two(x,y)
# def factorial(n):
#     f=1
#     for i in range(1,n+1):
#         f*=i
#     print(f"factorial of {n} = {f}")
# factorial(4)
# num=int(input("enter a number"))
# factorial(num)
# def isprime(n):
#     for i in range(2,(n//2)+1):
#         if n%i==0:
#             print("it is not prime number: false")
#             break
#     else:
#         print("it is odd prime number: true")
# isprime(11)
# isprime(9)
# def add(a=0,b=0):
#     print(a+b)
# add(33,44)
# add(3)
# add()
# add(2,3)
# def find_largest_number(a=0,b=0,c=0,d=0):
#     if a>b and a>c and a>d:
#         print("f {a} is greater")
#     elif b>c and b>d:
#         print("f {b} is greater")
#     elif c>d:
#         print("f {c} is greater")
#     else:
#         print("f {d} is greater")
# find_largest_number(22,11,44,99)
# find_largest_number(33,44,88)
# find_largest_number(55,78)
# def add(*args):
#     print("args:",args)
#     s=0
#     for i in args:
#         s=s+i
#     print("sum of args:",s)
# add(1)
# add(99,98)
# add(1,2,3,4,5)
# def largest(*args):
#     for i in args:
#         l=max(args)
#     print(l)
# largest(1,2,3,4,5)
# largest(90,91,92,93,94)
# def largest(*args):
#     l=args[0]
#     for i in args:
#         if i>l:
#             l = i
#     print("The largest number is",l)
# largest(1,2,3,4,5)
# largest(-1,-3,-9)
# def person(**kwargs):
#     print(kwargs)
#     print(kwargs.values())
#     print(kwargs.get("name"))
# person(name="vasudha",age=78,place="thrissur",salary=90000,fname="madhu")
# def calculate_total (**kwargs):
#     total=sum(kwargs.values())
#     if total>100:
#         total=total-total*(10/100)
#     print(total)
#     print("max value:",max(kwargs.values()))
# calculate_total(pen=10,book=30,pencil=30)
# def add(a,b):
#     c=a+b
#     print("c=",c)
#     return c
# v=add(2,3)
# print(v)
# x=add(45,45)
# print(x)
# def fact(n):
#     if n<=1:
#         return n
#     else:
#         f=n*fact(n-1)
#         return f
# print(fact(4))
# def rev(s):
#     if len(s)== 1:
#         return s
#     return s[-1]+rev(s[:-1])
# print(rev("vasu"))
# def power(x,n):
#     if n==0:
#         return 1
#     elif n>0:
#         return x*power(x,n-1)
#     else:
#         return 1/power(x,n-1)
# print(power(2,3))
# print(power(4,8))
# print(power(5,10))
# def is_palindrome(a):
#     if len(a) <= 1:
#         return True
#     if a[0] == a[-1]:
#         return is_palindrome(a[1:-1])
#     else:
#         return False
# print(is_palindrome("malayalam"))
# print(is_palindrome("python"))
# print(is_palindrome("noon"))
# def sum_of_digits(n):
#     if n<10:
#         return n
#     else:
#         return n%10+sum_of_digits(n//10)
# print(sum_of_digits(226))
# print(sum_of_digits(1769))
# print(sum_of_digits(22))
# add=lambda x,y:x+y
# print(add(5,6))
# n1=int(input("Enter first"))
# n2=int(input("Enter second"))
# print(add(n1,n2))
# a,b,c=88,99,44
# x=lambda a,b,c:a if (a>b and a<c) else (b if b<c else c)
# print(x(a,b,c))
# l=[1,2,3,-9,-8,-7,-5]
# b=list(filter(lambda i:i>0,l))
# print(b)
# l=[1,2,3,4,5,6,7,5,4,3]
# b=list(filter(lambda i:i%2==0,l))
# print(b)
# l=["annmary","cat","carrot","maya","pen","morning"]
# a=list(filter(lambda s:len(s)>4,l))
# print(a)
# l=["annmary","james","joy","morning","pen","books"]
# a=list(filter(lambda s:'a' not in s,l))
# print(a)
# li=[1,2,3,4,5,6,7,8,9]
# a=list(map(lambda x: (x*2),li))
# print(a)
# li=[1,2,3,4,5,6,7,8,9,10]
# a=list(map(lambda x:(x*7),li))
# print(a)
# import math
# help(math)
# num=int(input("Enter a number:"))
# a=math.factorial(num)
# print(a)
# import math as m
# num=int(input("Enter a number: "))
# a=m.factorial(num)
# print(a)
# print("sqrroot=",m.sqrt(num))
# from math import factorial
# num=int(input("Enter a number: "))
# a=factorial(num)
# print(a)
# from math import *
# num=int(input("Enter a number: "))
# print(sqrt(num))
# print(pow(7,2))
# print(sin(num))
# print(cos(num))
# print(cos(2))
# print(floor(3.9))
# print(ceil(2.1))
# print(round(2.1347678,3))
import datetime
# mydate=datetime.date(2025,9,19)
# print(mydate)
# print(type(mydate))
# print(mydate.weekday())
# t=datetime.date.today()
# print("today is",t)
# print("current year",t.year)
# print("current month",t.month)
# print("current day",t.day)
# print("week",t.weekday())
# today1=datetime.date.today()
# print("current date and time is",today1)
# mydob=datetime.date(1999,3,1)
# t=datetime.date.today()
# if t.month<mydob.month:
#     age=t.year-mydob.year-1
# else:
#     age=t.year-mydob.year
# print(age)
# import random
# list=[1,2,3,4,5]
# print((random.choice(list)))
# r1=random.randint(10,100)
# print(r1)
# r2=random.randrange(10,100,2)
# print(r2)
# r2=random.uniform(1,2)
# print(r2)
# li=[1,2,3,4,5]
# random.shuffle(li)
# print(li)
# import random
# list1=["rock","paper","scissors"]
# ymark=0
# cmark=0
# for i in range(5):
#     computer=random.choices(list1)
#     your=input("rock,paper,scissor")
#     print("computer output:",computer)
#     if your!="rock" and your!="paper" and your!="scissor":
#         print("Invalid input")
#     elif computer==your:
#         print("it is tie")
#     elif((your=="rock" and computer=="paper") or
#          (your=="paper" and computer=="scissor")or
#          (your=="scissor" and computer=="rock")):
#         cmark+=1
#         print("you loss")
#     else:
#         ymark+=1
#         print("you win")
#     if cmark>ymark:
#         print("GAME OVER \nYou loss!Better luck next time")
#     elif ymark>cmark:
#         print("GAME OVER/n You win! i' will get it next time")
#     else:
#         print("It's draw")

# import keyboard
# import pyttsx3
# num=0
# e = pyttsx3.init()
# while True:
#     if keyboard.read_key()=="a":
#         num=num+1
#         e.say("next token is"+ str(num))
#         e.runAndWait()
#         # e.stop()
#









