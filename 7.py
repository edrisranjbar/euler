def is_prime(n):

    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

index = 2
counter = 0
while True:
    if is_prime(index):
        counter += 1
        
    if counter == 10_001:
        print(counter, index)
        break
    index += 1