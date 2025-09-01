print("Hello, I will help you add up all of the natural numbers")
limit = int(input("What number should I add up to? :"))
sum = 0
i = 1
while i <= limit:
    sum = sum + i
    i = i + 1
print("The sum of numbers are:" ,sum)