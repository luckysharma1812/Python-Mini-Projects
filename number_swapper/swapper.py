# Swapping three numbers without using external variables
a = float(input("Enter first number (a): "))
b = float(input("Enter second number (b): "))
c = float(input("Enter third number (c): "))

print(f"Before swapping: a = {a}, b = {b}, c = {c}")

# Swapping: a -> b, b -> c, c -> a
a, b, c = b, c, a

print(f"After swapping: a = {a}, b = {b}, c = {c}")
