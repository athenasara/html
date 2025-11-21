# for i in range(10):
#     print("hello",i)
# for i in range(1,10):
#     print("hello")
# for i in range(1,10,2):
#     print(i)
# for i in range(0,11,2):
#     print(i)
# for i in range(3,50,3):
#     print(i)
# n=int(input("enter a number"))
# for  i in range(1,11):
#     print(f"{i}*{n}={i*n}")
# print("welcome",end=",")
# print("to python")
# print("hai")
# print("hello hai")
# print("hai \n hello")
# n=4
# for _ in range(n):
#      print("*",end="")
# n=4
# s=0
# for i in range(1,n+1):
#      s=s+i
# print(s)
# n=5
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
#     print(n*"*")
# n=4
# for i in range(n):
#     for j in range(i+1):
#        print("*",end=" ")
#     print()
# n=4
# for i in range(n,0,-1):
#     print(i*"*")
# n=4
# for i in range(n):
#     print(i*" "+n*"* ")
# n=4
# for i in range(n):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(i+1):
#         print("*",end=" ")
#     print()
# n=4
# for i in range(0,-1,n):
#     print(i* "*")
# n=4
# for i in range(n):
#     for j in range(2*i+1):
#       print("*",end=" ")
#     print()
# n=7
# for i in range(n):
#     for j in range(n):
#         if i==j or i+j==n-1 or j==n//2 or i==n//2:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#
#     print()
# n=4
# for i in range(1,n+1):
#     for j in range(1, i+1):
#         print(j,end=" ")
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
# n=5
# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
# n=4
# for i in range(n):
#     for j in range(n):
#         print(i+1,end="")
#     print()
# n=int(input("enter a number"))
# if n<=1:
#     print("undefined")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             print("not a prime")
#             break
#     else:
#         print("it is a prime")
# for i in range(10):
#     if i==5:
#         break
#     print(i,end=" ")
# for i in range(10):
#     if i==5:
#      continue
#     print(i,end=" ")
# num=int(input("enter a number:"))
# rev=0
# while num>0:
#     last=num%10
#     rev=rev*10+last
#     num=num//10
# print(f"reverse of digit of = {rev}")
# num=int(input("enter a number"))
# sum=0
# while num>0:
#     last_num=num%10
#     sum=sum+last_num
#     num=num//10
# print(f" sum of number is {sum}")
# n1=0
# n2=1
# num_seq=8
# i=0
# while i<num_seq:
#     print(n1)
#     c=n1+n2
#     n1=n2
#     n2=c
#     i+=1
# n=5
# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
















