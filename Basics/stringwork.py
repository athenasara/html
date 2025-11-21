# s="mahathma gandhi"
# print(type(s))
# print(s)
# print(len(s))
# s="mahathma gandhi"
# print(s)
# print(s[0])
# print(s[-1])
# print(s[4])
# print(s[-3])
#
# s="mahathma gandhi"
# print(s[1:7])
# print(s[:9])
# print(s[8:])
# # print(s[:])
# print(s[1:11:2])
# print(s[::2])
# print(s[::-1])
# print(s[::])
# s="strings"
# s1=sorted(s)
# print(s1)
# s="mahathma gandhi"
# print(s.index("h"))
# print(s.index("t"))
# s="mahathma gandhi"
# print(s.count("a"))
# print(s.count("s"))
# print(s.count("i"))
# s="hai! how are you"
# print(s.split("!"))
# str1="hjkl"
# print(str1.upper())
# str2="GHJK"
# print(str2.lower())
# str="hello i am fine"
# print(str.capitalize())
# str="28834"
# print(str.isdigit())
# str="jjjjmmm"
# print(str.isalpha())
# str2="h88776"
# print(str2.isalnum())
# str="mahathma gandhi"
# s=input("enter character to search:")
# if s in str:
#     print("present")
# else:
#     print("not")
# abcd="hgjggg"
# for i in abcd:
#     print(i)
# str="hello i am fine"
# print(str.capitalize())
# s="hai"
# s1="hello"
# print(s+s1)
# a="Isabel"
# l=len(a)
# mid=l//2
# print(f"middle character of {a[mid]}")
# string=input("enter your string")
# rev=string[::-1]
# if string==rev:
#     print("the string is palindrome")
# else:
#     print("the string is not palindrome")
# a=input("enter a string")
# swapped=a[-1]+a[1:-1]+a[0]
# print(swapped)
# b=input("enter a string")
# rep=""
# for i in b:
#     if(b.count(i)>1 and i not in rep):
#          rep+=i
# print("repeated character are:",rep)
# li=[1,2,3,4,5]
# print(li)
# list1=["vami","vami",2,1,11,"234", True,"kjhj"]
# print(list1)
# print(type(list1))
# print(type(list1))
# l=[x for x in range(1,101)]
# print(l)
# print(type(l))
# print(len(l))
# l=[x for x in range(1,101,3)]
# print(l)
# l=[x for x in "athena"]
# print(l)
# list1=["vami","vami",2,1,11,"234",True]
# print(list1[0])
# print(list1[1])
# print(list1[-1])
# list1=["vami","vami",2,1,11,"234",True]
# print(list1[1:6])
# print(list1[:6])
# print(list1[:])
# print(list1[1:7:2])
# a,b,c=[int(x)for x in input("enter three numbers separated").split()]
# print(a)
# print(b)
# print(c)
# list1=["vanu", "jacob",2,1,11,"234",True]
# print(list1[0])
# list1[0]="hi"
# print(list1)
# list1[-1]=9
# print(list1)
# list1[4]=9
# print(list1)
# list1=["varsha" ,"vami",2,1,11,"234",True]
# list1.append(2)
# print(list1)
# list1.append("varun")
# print(list1)
# list1.append(False)
# print(list1)
# list1.append(2.7)
# print(list1)
# list1=["vami","vami",2,1,11,"234",True]
# print(list1)
# list1.insert(2,"apple")
# print(list1)
# list1.insert(3,"10001")
# print(list1)
# list1.insert(1,"abcd")
# print(list1)
# list1=["vami","vami",2,1,11,"234",True]
# print(list1)
# list1.extend([1,2,3,4,"ggg",False])
# print(list1)
# l1=[1,2,3,4,"hhhh",False]
# l2=["vami","vami",2,1,11,"234",True]
# c=l2+l1
# print(c)
# list1=["athena","vani",2,1,11,False]
# list1.pop()
# print(list1)
# list1.pop()
# print(list1)
# list1.pop(0)
# print(list1)
# list1.pop(-2)
# print(list1)
# list1=["athena","vani",2,1,11,False]
# list1.remove(1)
# print(list1)
# list1.remove("vani")
# print(list1)
# list1=["vami","vami",2,1,11,"234",True]
# list1.clear()
# print(list1)
# list1=["vami","vami",2,1,11,"234",True]
# del(list1)
# print(list1)
# list1=["vami","vami",2,1,11,"234",True]
# print(list1.index("vami"))
# list1=["vami","vami",2,1,11,"234",True]
# print(list1.count("vami"))
# l=[[1,2,3,4],["kk","ll","hh"]]
# print(len(l))
# print(l[0])
# print(l[0][2])
# l=[1,2,3,4,5]
# for i in l:
#     print(i)
# l=[1,2,3,4,5]
# if 5 in l:
#     print("yes")
# else:
#     print("no")
# n=int(input("enter a number in a list"))
# mylist=[]
# for i in range(n):
#     item=int(input("enter item to input:"))
#     mylist.append(item)
# print(mylist)
# n=["anju","manu","manju"]
# nameswitha=[]
# for name in n:
#     if name[0]=="a" or name[0]=="A":
#         nameswitha.append(name)
# print(nameswitha)
# set1={"abc","abc","asdf",123,"anju",True,1,0,False}
# print(type(set1))
# print(set1)
# print(len(set1))
# set1={"aaa","ssss","dddd"}
# set2={"abc","asfd",123,"anju",True,1}
# set1.update(set2)
# print(set1)
# set2={"abc","abc","asdf",123,"anju",True,1}
# set2.clear()
# print(set2)
# set2={"abc","abc","asdf",123,"anju",True,1}
# del set2
# print(set2)
# s={"aaa","vvv","nnn","fff","ddd"}
# s1={"aaa","ggg","vvv","hhh","fff"}
# s2=s1.intersection(s)
# print(s2)
# s={"aaa","vvv","nnn","fff","ddd"}
# s1={"aaa","ggg","vvv","nnn","hhh","fff"}
# s.intersection_update(s1)
# print(s)
# s={"aaa","vvv","nnn","fff","ddd"}
# s1={"aaa","ggg","vvv","hhh","fff"}
# s2=s.difference(s1)
# print("s2=",s2)
# s={"aaa","vvv","nnn","fff","ddd"}
# s1={"aaa","ggg","vvv","hhh","fff"}
# s.difference_update(s1)
# print(s)
# s4={"aaa","vvv","nnn","fff","ddd"}
# s5={"aaa","ggg","vvv","hhh","fff"}
# s=s4.symmetric_difference(s5)
# print("s",s)
# s4={"aaa","vvv","nnn","fff","ddd"}
# s5={"aaa","ggg","vvv","hhh","fff"}
# s4.symmetric_difference(s5)
# print(s4)
# s={"aaa","vvv","nnn","fff","ddd"}
# s1={"aaa","ggg","vvv","hhh","fff"}
# s2=s.union(s1)
# print("s2",s2)
# s6={"aaa","vvv","nnn","fff","ddd"}
# s7=frozenset(s6)
# print(s7)
# print(type(s7))
# l=[1,2,3,4,5,1,2,3,4]
# print(l,type(l))
# l=list(set(l))
# print(l,type(l))
# s1={1,2,3,4,5,}
# item=int(input("enter item:"))
# if item in s1:
#     print("present")
# else:
#     print("not present")
# t=("anju","vami","vasudha",123,123,2,2,7,8)
# print(t)
# print(type(t))
# print(len(t))
# t=("anju","vami","vasudha",123,123,2,2,7,8)
# print(t[3])
# print(t[0])
# print(t[-1])
# print(t[-2])
# t=("anju","vami","vasudha",123,"vasudha",123,2,2,7,8)
# print(t[0:4])
# print(t[0:3])
# print(t[1:])
# print(t[:])
# print(t[0:9:2])
# t=("anju","vami","vasudha",123,"vasudha",123,123,2,2,7,8)
# print(t.index("vami"))
# print(t.count("vasudha"))
# t=("anju","vami","vasudha",123)
# t2=("midhun","reshma",2345)
# print(t+t2)
# t=(1,2,3)
# a=t*4
# print(a)
# t=(1,2,3)
# t4=(123,345,567)
# t5=(t,t4)
# print("t5=",t5)
# print(len(t5))
# print(t5[0])
# print(t5[0][2])
# t=(1,2,3)
# for i in t:
#     print(i)
# t=1,2,3
# if 22 in t:
#     print("present")
# else:
#     print("not present")
person={"Name":"Akhil",
        "Age":"jhgggfhghj",
        "Phone":786754,
        "Phone": 786754,
        "pass":True
        }
# print(person)
# print (type(person))
# print(len(person))
# y=person.items()
# print(y)
# x=person.keys()
# print(x)
# x1=person.values()
# print(x1)
# x3=person.get("Name")
# print(x3)
# x3=person.get("Age")
# print(x3)
# person.update({"Name":"anu"})
# print(person)
# person.update({"Salary":"50000"})
# print(person)
# print(person)
# person.popitem()
# print(person)
# person.pop("Age")
# print(person)
# person.clear()
# print(person)
# # del person
# # print(person)
# for i in person:
#     print(i)
# for i,j in person.items():
#     print(i,j)
# if "Age" in person:
#     print("present")
#     print(person.get("Age"))
# else:
#     print("no such key")
# marks={
#     "maths":94,"english":90,"python":78,"arts":78
# }
# print(sum(marks.values()))
# print(max(marks.values()))
# print(min(marks.values()))
# st={}
# a=int(input("enter the num of subjects:"))
# for i in range(a):
#     sub=input("enter the subjects:")
#     mar=int(input("enter the mark:"))
#     st.update({sub:mar})
# print(st)
# mark=sum(st.values())
# print("total maek:",mark)
# print("minimu mark:",min(st.values()))
# print("max mark:",max(st.values()))
# print("average=",mark/a)

