# String="good morning"
# charactertoremove="o"
# result=""
# i=0
# while i<len(String):
#     if String[i]!=charactertoremove:
#         result+=String[i]
#     i+=1
# print(result)

# str="athena"
# uniquechar=""
# i=0
# while i<len(str):
#   if str[i] not in uniquechar:
#       uniquechar+=str[i]
#   i+=1
# print(uniquechar)
# a="pythonprogramming"
# rep=""
# for i in a:
#     if(a.count(i)>1 and i not in rep):
#          rep+=i
# print("repeated character are:",rep)
# a="ilovepython"
# vowels=['a', 'e', 'i', 'o', 'u']
# count=0
# for char in a:
#     if char in vowels:
#         count+=1
# print("Number of vowels :",count)
# b="ilovepython"
# vowels=['a','e','i','o','u']
# for char in b:
#     if char in vowels:
#         print(char,end="")
# c=input("Enter a string: ")
# if c[0].isdigit():
#     print("String starts with digit")
# elif c[0].isalpha():
#     print("String starts with alphabet")
# else:
#     print("String starts with symbol")
# s="athena"
# chartocheck="a"
# indexpositions=""
# for i in range (len(s)):
#     if s[i]==chartocheck:
#         indexpositions+=str(i)+" "
# if indexpositions:
#     print(f"Character'{chartocheck}' found at positions:",indexpositions)
# else:
#     print(f"Character'{chartocheck}' not found in string.")

# a=input("Enter a string")
# k=1
# result=""
# for char in a:
#     count=a.count(char)
#     if count > k and char not in result:
#         result+=char+" "
# if result:
#     print(f"Character with frequency greater than {k}:",result)
# else:
#     print(f"character found with frequency less than {k}:",result)