choice = int(input("What number would you like me to count to?: "))
x = 0
while x < choice:
    x = x + 1
    print(x)
print("Counting backwards:")
y = choice
while y > 0:
    print(y)
    y = y - 1