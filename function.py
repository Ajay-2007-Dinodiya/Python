# def calculator(a, b):
#     print("Addition:", a + b)
#     print("Subtraction:", a - b)
#     print("Multiplication:", a * b)
#     if b != 0: 
#         print("Division:", a / b)
#     else:
#         print("Division not possibe")

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# calculator(num1, num2)
                            # factorial code 

# def factorial(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact=fact*i
#     return fact


# num = int(input("enter number :"))
# result = factorial(num)
# print(result)
                        # sum of number 

# def sum(n):
#     total = 0
#     for i in range(1, n+1):
#         total += i
#     return total

# num = int(input("Enter num: "))
# print(sum(num))




# n = int(input("enter number :"))
# ord = len(str(n))
# sum = 0
# temp = n

# while(n>0):
#     digit= n%10
#     sum+=digit**ord
#     n = n//10

# if temp == sum :
#     print(" it is an armstrong num")
# else :
#     print(" it is not armstrong num")


# i = 100
# while(i>=1):
#     print(i)
#     i-=1
# print("loop ended")



# n = int(input("enter number:"))
# i = 1
# while(i<=10):
#     print(n*i)
#     i+=1
# print("code successful")


# n = int(input("enter the num"))
# i = 1
# fact = 1
# while(i<=n):
#     fact *= i
#     i+=1
# print("factorial of num is", fact)


# i =1 
# while(i<=20):
#     if(i %2 == 0):
#         print(i, "is even")
#     else:
#         print(i,"is odd")
#     i+=1
# print("loop ended")
       # code for checking str mei charcater aa rha h ya nahi
# def check(x,y):
#     if y in x :
#         return (True)
#     else:
#         return (False)
# print(check("My name is Ajay","z"))
   

#positional arguement
# def report(name,subject,marks):
#     if(marks==100):
#         print("A")
#     elif(marks==90):
#         print("B")
#     elif(marks==70):
#         print("C")
# report(subject="Maths",name="Ajay",marks=70)


# def Rectangle(l, b=5):
#     area = l * b
#     return area

# result = Rectangle(l=9)   
# print(result)
# print("area of rectangle", result)


# def sum(*args):
#     s = 0
#     for i in args:
#         s += i   
#     return s

# print(sum(1,2,3))


# def add (*wow):
#     print(type(wow))
# add(5,6,7,8)


# def add(*args):
#     sum = 0
#     for i in args:
#         sum+=i
#     return sum
# s = add(1,2,3,4)
# print(s)

# def largest(*args):
#     product =1
#     for i in args:
#         product*=i
#     return product
# s = largest(1,2,3)
# print(s)
    

# def join(*s):
#     news = " "
#     for i in s:
#         news+=i
#     return news
# s = "Ajay Dinodiya"
# print(s)

def even(*args):
    count = 0
    for i in args:
        if i %2 == 0:
            count+=1
    return count
print(even(2,4,5,7,9))