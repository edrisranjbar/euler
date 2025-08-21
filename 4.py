def is_palindorm(n):
    return str(n) == str(n)[::-1]

numbers = []
for i in range(1000, 100, -1):
    for j in range(1000, 100, -1):
        n = i * j
        if is_palindorm(n):
            numbers.append(n)
            break
numbers.sort()
print(numbers[-1])