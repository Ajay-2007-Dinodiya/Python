# # quees 18

# num = int(input("Enter the number: "))
# if(num % 3 == 0):
#     if(num > 50):
#         print('High Div3')

#     elif(num < 10):
#         print("low Div3")

#     else:
#         print("Mid Div3")

# else:
#     print("Not Div3")
# code for fibonacii series
# number = int(input("Enter number: "))
# a, b = 0, 1
# print("Fibonacci series:")

# for i in range(number):
#     print(a, end=" ")
#     a, b = b, a + b
# code for leap year 
# year = int(input("enter year :"))

# if(year % 400 == 0 and year % 100 == 0) :
#      print(year, "is a leap year ")
# elif(year % 4 == 0 and year % 100 !=0 ):
#      print(year, "is a leap year")
# else:
#      print(year, "is not a leap year")
# code for palindrome
# num =  int(input("enter number :"))
# temp = num
# reverse = 0
  
# while(num > 0) :
#     digit = num %10 
#     reverse = reverse * 10 + digit 
#     num = num // 10 

# if(temp == reverse):
#     print("number is palindrome")
# else :
#     print("number is not palindrome")
# code for armstrong number
# n = int(input("enter number :"))
# sum = 0 
# order = len(str(n))
# copy_num = n
# while(n>0):
#     digit = n % 10
#     sum += digit ** order
#     n = n // 10
#     if(sum == copy_num) :
#         print(n , " is the armstrong number")
#     else:
#         print(n , " is not an armstrong number")
  # string  ke andar vowel or constant ki value count karna 
# s = input("enter a string :").lower()
# v = c = 0
# for i in s :
#     if i in "aeiou" :
#         v += 1 
#     else :
#         c += 1
# print("number of vowel",v )
# print("number of constant",c)
palin=int(input("enter"))
sum=0
d=str(palin)
for s in d:
  sum+=int(s)**len(d)
if sum==palin:
  print("its armstrong")
else:
  print("not")

