def count_divisors(n):
    count = 0
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i != n // i:
                count += 2
            else:
                count += 1
    return count


for i in range(5_000, 5_000_000):
    sum = 0
    for j in range(1, i + 1):
        sum += j
    if count_divisors(sum) > 500:
        print(sum)
        break