#all the even numbers are placed before all the odd number.
# Arrange list such that even numbers come first, then odd numbers

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

even = []
odd = []

for num in arr:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

result = even + odd

print("Output:", *result)
