number = int(input("Choose a number that you want me to check: "))

sum = 0
temp = number
while temp > 0:
    digit = temp%10
    sum += digit**3
    temp//=10
if number == sum:
    print(number, "is an armstrong number")
else:
    print(number, "is not an armstrong number")