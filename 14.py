def collatz_sequence(n):
    seq = [n]
    while seq[-1] != 1:
        if n % 2 == 0:
            n //= 2
            seq.append(n)
        else:
            n = n * 3 + 1
            seq.append(n)
    return len(seq)


largest_count = 0
for i in range(2000, 1000000):
    count = collatz_sequence(i)
    if count > largest_count:
        largest_count = count
        print(i, largest_count)