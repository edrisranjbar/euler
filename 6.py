sum = 0
sum2 = 0

for i in range(1,101):
    sum += i ** 2
    sum2 += i

sum2 **= 2
result = sum2 - sum

print(sum, sum2, result)