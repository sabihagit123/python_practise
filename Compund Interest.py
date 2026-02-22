
P = int(input("Enter Princial :"))
R = int(input("Enter Rate :"))
T = int(input("Enter Timee :"))
A = P * (1 + R/100) ** T
CI = A - P

print("Compound interest:", CI)