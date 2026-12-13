from itertools import islice


def prime_generator():
    primes = []
    n = 2
    while True:
        is_prime = True
        for p in primes:
            if p * p > n:
                break
            if n % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(n)
            yield n
        n += 1


for i in islice(prime_generator(), 20):
    print(i)
