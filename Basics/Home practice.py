# n=int(input("enter a number :"))
# if n%5==0:
#     print("it is a multiple of 5")
# else:
#     print("it is not a multiple of 5")
# a=int(input("enter a number"))
# if a%2==0:
#     print("it is even number")
# else:
#     print("it is odd number")
# a=int(input("enter 3 digit number"))
# if a>=100 and a<1000:
#     print("it is 3 digit number")
# else:
#     print("it is not 3 digit number")
# a=int(input("enter 1st number"))
# b=int(input("enter 2nd number"))
# if a>b:
#     print(f"{a} is greater")
# else:
#     print(f"{b} is greater")
# a=66
# b=44
# c=11
# if a>=b and a>=c:
#     print(f"{a} is greater")
# elif b>=c:
#     print(f"{b} is greater")
# else:
# #     print(f"{c} is greater")
# a=int(input("enter a  number"))
# if a%3==0 and a%5==0:
#     print("meta data")
# elif a%5==0:
#     print("data")
# elif a%3==0:
#     print("meta")
# else:
#     print("it is not meta data")
# a=int(input("enter your age"))
# if a in range(1,13):
#     print("your are child")
# elif a in range(13,20):
#     print("your are teenager")
# elif a in range(20,60):
#     print("your are adult")
# elif a >=60:
#     print("your are senior")
# else:
#     print("type a valid age")
# b=int(input("enter a year"))
# if b%400==0:
#     print("It is a leap year")
# elif b%100!=0 and b%4==0:
#     print("It is a leap year")
# else:
#     print("It is not a leap year")
# bal=10000
# withdrawamount=int(input("enter amount"))
# if withdrawamount > bal:
#     print("insufficient funds")
# elif withdrawamount%100!=0:
#     print("enter a multiple of 100")
# else:
#     bal=bal-withdrawamount
#     print("withdraw successful")
#     print("Your current balance is:",bal)
# Pin=1234
# bal=15000
# Userpin=int(input("Enter Pin Number : "))
# if Userpin==Pin:
#     Withdrawamount=int(input("Enter withdraw Amount : "))
#     if Withdrawamount>bal:
#         print("insufficient balance")
#     elif Withdrawamount%100!=0:
#         print("Enter a multiple of 100")
#     else:
#         bal=bal-Withdrawamount
#         print("Withdraw sucessfull")
#         print("Your current balance is:",bal)
# else:
#     print("enter a valid pin")
# mark=int(input("enter your mark"))
# if mark<=100 and mark>=0:
#     if mark>30:
#         print("pass")
#         if mark>90 and mark<100:
#             print("A+")
#         elif mark>=80:
#             print("A")
#         elif mark>=70:
#             print("B+")
#         elif mark>=60:
#             print("B")
#         elif mark>=50:
#             print("C+")
#         elif mark>=40:
#             print("C")
#         elif mark>=30:
#             print("D+")
#
#     else:
#         print("fail")
# else:
#     print("enter a valid mark")
# for i in range(20):
#     print(i,end =" ")
# for i in range(10):
#     print("hello")
# for i in range(1,20):
#     print(i)
# for i in range(1,20,3):
#     print(i)
# for i in range(3,50,3):
#     print(i)
# n=int(input("enter a number"))
# for i in range(1,11):
#     print(f"{i} x {n} = {i*n}")
# n=int(input("enter a number"))
# for i in range(1,11):
#     print(f"{n}+{i}={n+i}")
# print("welcome",end=" ")
# print("athena")
# print("hi")
# print("athena\nwelcome")
# print("you are great")
# print("you are\namazing person")
# n=4
# for a in range(n):
#     print("*",end="")
# n=int(input("enter a number"))
# s=0
# for i in range(1,n+1):
#     s=s+i
#     print(s)
# n=5
# s=0
# for i in range(1,n+1):
#     s=s+i
#     print(s)
# n=int(input("enter a number"))
# s=1
# for i in range(1,n+1):
#     s=s*i
# print(s)
# n=4
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print()
# n=4
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()
# n=4
# for i in range(n):
#     for j in range(n-i):
#         print("*",end="")
#     print()
# n=4
# for i in range(n):
#     for j in range(i):
#         print(" ",end="")
#     for j in range(n):
#         print("*",end=" ")
#     print()
# n=4
# for i in range(n):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(i+1):
#         print("*",end=" ")
#     print()
# n=4
# for i in range(n):
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
# n=7
# for i in range(n):
#     for j in range(n):
#         if i==j or i+j==n-1 or j==n//2 or i==n//2:
#             print("*",end="")
#         else:
#             print(end=" ")
#     print()
# n=4
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
# n=4
# for i in range(n):
#     for j in range(i+1):
#         print((j*2)+1,end=" ")
#     print()
# n=4
# c=1
# for i in range(n):
#     for j in range(i+1):
#         print(c,end=" ")
#         c+=1
#     print()
# n=4
# for i in range(n):
#     for j in range(n):
#         print(i+1,end=" ")
#     print()
# n=int(input("enter a number"))
# if n<=1:
#     print("undefined")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             print("it not prime")
#             break
#         else:
#             print("it is a prime")
# for i in range(10):
#     if i==5:
#         break
#     print(i,end=" ")
# for i in range(10):
#     if i==5:
#      continue
#     print(i,end=" ")
# n=int(input("enter your number"))
# rev=0
# while n>0:
#     lastnumber=n%10
#     rev=rev*10+lastnumber
#     n=n//10
# print(f" reverse of number is {rev}")
# a=int(input("enter a number"))
# sum=0
# while a>0:
#     lastnumber=a%10
#     sum=sum+lastnumber
#     a=a//10
# print(f"sum is {sum}")
# a1=0
# a2=1
# num_seq=10
# i=0
# while i<num_seq:
#     print(a1)
#     c=a1+a2
#     a1=a2
#     a2=c
#     i+=1
# print(c)
# a="Welcome"
# print(a.index("e"))
# print(a.count("e"))
# a=input("enter a string")
# n=input("enter a character to search:")
# if n in a:
#     print("present")
# else:
#     print("not present")
# a="abcdfeh"
# for i in a:
#     print(i)
# s="Hi"
# s1="Athena"
# print(s+s1)
# s=input("enter a string")
# l=len(s)
# middle=l//2
# print(middle)
# string=input("enter a string")
# rev=string[::-1]
# if string==rev:
#     print("the string is palindrome")
# else:
#     print("the string is not palindrome")
# a=input("enter a string")
# swapped=a[-1]+a[1:-1]+a[0]
# print(swapped)
# n=input("enter a string")
# rep=""
# for i in n:
#     if(n.count(i)>1 and i not in rep):
#         rep+=i
#     print("repeated character from string are",rep)
# a="youraregreat"
# s=input("enter the character you want search:")
# if s in a:
#     print("it is present")
# else:
#     print("it is absent")
# a="hfgh"
# for i in a:
#     print(i)
# a="hi"
# b=" Anu"
# print(a+b)
# s=input("enter a string")
# l=len(s)
# middle=l//2
# print(f"middle character of s: {middle}")
# c=input("Enter a string:")
# rev=c[::-1]
# if c==rev:
#     print("the string is a palindrome")
# else:
#     print("the string is not a palindrome")
# a=input("enter a name:")
# swapped=a[-1]+a[1:-1]+a[0]
# print(swapped)
# b=input("enter a string")
# rep=""
# for i in b:
#     if b.count(i)>1 and i not in rep:
#         rep+=i
# print("repeated characters are:",rep)
# a="good morning"
# chartoremove="o"
# result=""
# i=0
# while i<len(a):
#     if a[i]!=chartoremove:
#         result+=a[i]
#     i+=1
# print(result)
# s="athena"
# uniquechar=""
# i=0
# while i<len(s):
#     if s[i] not in uniquechar:
#         uniquechar+=s[i]
#     i+=1
# print(uniquechar)
# a="ilovepython"
# vowels="aeiou"
# count=0
# for char in a:
#     if char in vowels:
#         count+=1
# print("Number of vowels:",count)
# a="ilovepython"
# vowels="aeiou"
# for char in a:
#     if char in vowels:
#         print(char,end="")
# a=input("Enter a string:")
# if a[0].isdigit():
#     print("String starts with digit")
# elif a[0].isalpha():
#     print("String starts with alphabet")
# else:
#     print("String starts with symbols")
# b="athena"
# chartocheck="a"
# indexposition=""
# for i in range (len(b)):
#     if b[i]==chartocheck:
#         indexposition+=str(i)+" "
# if indexposition:
#     print(f"character'{chartocheck}' found at position",indexposition)
# else:
#     print(f"character'{chartocheck}' not found in string")
from itertools import count

# a=input("enter a string")
# k=1
# result=""
# for char in a:
#     count=a.count(char)
#     if count>k and char not in result:
#         result+=char+" "
# if result:
#     print(f"Character with frequency greater than {k} is: {result}")
# else:
#     print(f"Character with frequency less than {k} is: {result}")
# list1=["Athena","raj",123,23]
# list1.append(3)
# print(list1)
# list1=["Athena","raj",123,23]
# list1.insert(1,"Gavin")
# print(list1)
# list1=["Athena","raj",123,23]
# list1.extend([4,5,6])
# print(list1)
# list1=["Athena","raj",123,23]
# list1.pop(2)
# print(list1)
# a=int(input("enter number of elements in list:"))
# l1=[]
# for i in range(a):
#     item=int(input("enter item to input:"))
#     l1.append(item)
# print(l1)
# l1=["Maya","Athena","Kevin","Annette","ayesha","arathy","Ayushman","Jacob","David"]
# l=[]
# for i in l1:
#     if i[0]=="a" or i[0]=="A":
#         l.append(i)
# print(l)
# l=[int(x) for x in input("enter the number separated by spaces:").split()]
# squarerevese=[x**2 for x in l][::-1]
# print("Square all elements of a list",squarerevese)
# n=input("enter a number separated by spaces").split()
# k=1
# result=[]
# for i in n:
#     count=n.count(i)
#     if count>k and i not in result:
#         result.append(i)
# if result:
#     print(f"Elements with frequency greater than {k} are: {result}")
# else:
#     print(f" element with frequency less than {k} are: {result}")
# b=[1,3,4,9,34,4,3,1,10,12,13]
# itemtoremove= [1,3,4]
# newlist=[]
# for i in b:
#     if i not in itemtoremove:
#         newlist.append(i)
# print(newlist)
# nestedlist=[1,2,3],["James","Aaron",90,80],[2,3,4]
# flatlist=[]
# for i in nestedlist:
#     flatlist.extend(i)
# print(flatlist)
# list=[21,23,24,25,26,27,28]
# list[0],list[-1]=list[-1],list[0]
# print(list)
# c=[11,12,13,14,15,16,17,18,19,20]
# evennumber=[x for x in c if x%2==0]
# print(evennumber)
# oddnumber=[x for x in c if x%2!=0]
# print(oddnumber)
# evennumber=len(evennumber)
# print(evennumber)
# oddnumber=len(oddnumber)
# print(oddnumber)
# d=["Joy","Janet","Rebecca","Ramy","Rony","John"]
# l1=[]
# for i in d:
#     if "a" in i:
#         l1.append(i)
# print(l1)
# a=[1,4,90,45,73,1,4,90,33,45]
# uniquelist=[]
# for i in a:
#     if i not in uniquelist:
#         uniquelist.append(i)
# print("list of unique elements is",uniquelist)





