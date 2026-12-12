def find_primes (limit: int) -> list[int]:

    # if limit is less than 2 then return an empty list
    if limit < 2:
        return []

    # make a boolean list with size of (input + 1)
    is_prime = [True] * (limit+1)
    # mark index 0 and 1 to be False
    is_prime[:2] = [False, False]
    # set initial p to 2
    p = 2

    # while p^2 <= n, repeat the process
    while p*p <= limit:
        if is_prime[p]:
            for mul in range(p*p, limit + 1, p):
                is_prime[mul] = False

        p += 1

    indices = []
    for i in range(len(is_prime)):
        if is_prime[i]:
            indices.append(i)

    return indices

# go through primes and see if the difference between n and that particular prime
# is in prime_set and it if is then record it
def goldbach_pairs (n: int, primes, prime_set):

    answer = []

    for p in primes:

        # only have to check primes up to half, rest is abundant
        if p > n // 2:
            break
        if n - p in prime_set:
            answer.append((p, (n - p)))
    
    return answer

# takes in n, and computes every pair of even number > 2 and its corresponding number of ways
# that it can be written as a sum of two prime numbers

def preprocess (n: int) :
    primes = find_primes(n)
    prime_set = set(primes)

    # separated by remainder groups, easier for plotting and coloring
    points = {0: ([], []), 1: ([], []), 2:([], [])}

    for i in range(4, n + 1, 2):
        pairs = goldbach_pairs(i, primes, prime_set)
        count = len(pairs)
        points[i%3][0].append(i)
        points[i%3][1].append(count)

    return points
