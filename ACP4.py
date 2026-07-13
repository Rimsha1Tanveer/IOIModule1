# Armstrong Number Program

num = int(input("Enter a number: "))

original = num
digits = len(str(num))
total = 0

while num > 0:
    digit = num % 10          # Get last digit
    total = total + digit ** digits
    num = num // 10           # Remove last digit

if total == original:
    print(original, "is an Armstrong Number.")
else:
    print(original, "is not an Armstrong Number.")