#seq = "AJAY DINODIYA"

# print(seq.title())
# print(seq.capitalize()) 
# # print(seq.replace('A','B'))
# roll_no = int(input("enter your no"))
# Admission_no = int(input("enter your no"))

# for loop
# list = [1,2,3]
# for el in list:
#     print(el)
# fruit = ["APPLE", " ORANGE", "MELON"]
# for val in fruit:
#     print(val)
# tup = (1,2,3,4,5,6)
# for num in tup:
#     print(num)
# Bus Ticket System 

# Ticket prices
price_A = 50
price_B = 70
price_C = 100

# Counters for each route
count_A = 0
count_B = 0
count_C = 0

# Total earnings
total = 0

print("Welcome to Bus Ticket System")
print("Route A - Rs.50")
print("Route B - Rs.70")
print("Route C - Rs.100")
print("Type 'Exit' to stop buying tickets.\n")

while True:
    route = input("Enter route (A/B/C) or Exit: ")

    if route == "Exit":   # agar user Exit likhe toh program band
        break
    elif route == "A":
        count_A = count_A + 1     # Route A ka passenger count badhao
        total = total + price_A   # Total earnings mein 50 add karo
        print("Ticket booked for Route A")
    elif route == "B":
        count_B = count_B + 1
        total = total + price_B
        print("Ticket booked for Route B")
    elif route == "C":
        count_C = count_C + 1
        total = total + price_C
        print("Ticket booked for Route C")
    else:
        print("Invalid input! Please enter A, B, C, or Exit.")

# Final result
print("\n--- Summary Report ---")
print("Total Earnings = Rs.", total)
print("Passengers in Route A =", count_A)
print("Passengers in Route B =", count_B)
print("Passengers in Route C =", count_C)

