a,b = 1,2
sum = 2
while a <= 4_000_000:
    print(a)
    new = a + b
    a = b
    b = new
    if new % 2 == 0:
        sum += new

print("sum:",sum)