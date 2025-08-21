def is_prime(n):
    
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    
    return True

def get_largest_prime_factor(n):
    for i in range(int(n ** 0.5), 2, -1):
        if n % i == 0 and is_prime(i):
            return i

print(get_largest_prime_factor(600851475143))