n = 125

sum = 0
while (n != 0):
    result = n % 10
    sum = sum * 10 + result
    n = n // 10
print(sum)