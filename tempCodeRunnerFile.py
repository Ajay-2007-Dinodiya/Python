num = int(input("enter num of rows :"))
for i in range(0,num):
    for j in range(0,num-i):
        print(end=" ")
    for j in range(0,i):
        print("*" , end=" ")
    print()