# step 1:
primes = [2, 3, 5, 7, 11, 13, 17, 19]
highest_powers_of_primes = {}

# step 2: find the highest power that is ≤ 20
for prime in primes:
    for i in range(5):
        if prime ** i <= 20:
            highest_powers_of_primes[prime] = i

#step 3: the LCM is the product of these highest powers
lcm = 1
for x,y in highest_powers_of_primes.items():
    lcm *= (x ** y)

print(highest_powers_of_primes, lcm)