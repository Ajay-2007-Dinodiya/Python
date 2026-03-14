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
# fib0nacii series
# Program to display Fibonacci series up to n terms
n = int(input("Enter the number of terms: "))
a, b = 0, 1
print("Fibonacci series:")
for i in range(n):
    print(a)
    a, b = b, a + b
# code for checking prime number
# num = int(input("Enter number: "))

# if num == 1:
#     print("It is not a prime number")
# elif num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print("It is not a prime number")
#             break
#     else:
#         print("It is a prime number")
# else:
#     print("Number must be greater than 0")
# i = (1,31) 
# for i in range (1,31):
#     if ( i % 2 == 0 ):
#      print(i , end = " ")


# odd = 0
# even = 0
# for i in range (1,31):
#     if i % 2 == 0:
#         even +=1 
#     else:
#         odd += 1
# print("count of all odd num from 1 to 30:", odd)
# print(" count of all  num from 1 to 30", even)
# s = 'devsena'
# for i in range (len(s)):
#     if i % 2 == 0 :
#         print(s[i])
# for i in range ( -5,2,-1):
#     print(i)
#     # code for factorial 
#     num = int(input("Enter a number: "))
# fact = 1
# i = 1

# while i <= num:
#     fact = fact * i
#     i = i + 1

# print("Factorial of", num, "is:", fact)
# num = 5
# for i in range (num):
#     for j in range(1,i):
#         print(j,end= " ")
#     print()

# swaping using 3 rd variable 
a , b = 20,10
temp = a
a = b
b = temp
print(a,b)