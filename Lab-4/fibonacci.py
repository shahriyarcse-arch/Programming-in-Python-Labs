limit = int(input("Enter limit N: "))

a = 0
b = 1

print("Fibonacci numbers below", limit, ":")

while a < limit:
    print(a, end=" ")
    next_num = a + b
    a = b
    b = next_num
