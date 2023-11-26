import random
from math import isqrt

def is_prime_number(n):
    if n <= 3:
        return n > 1
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

def find_Greatest_Common_Divisor(x, y):
    smaller = 0
    gcd = 1
    if (x > y):
        smaller = y
    else:
        smaller = x
    for i in range(1, smaller + 1):
        if (x % i == 0 and y % i == 0):
            gcd = i
    return gcd

def extended_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t

    return old_r, old_s, old_t

def choose_2_random_large_prime_numbers(p_and_q):
    p = 0
    q = 0
    for i in range(0, 10000):
        p = random.randint(100, 1500)
        q = random.randint(100, 1500)
        if (is_prime_number(p) and is_prime_number(q) and abs(p - q) >= 30):
            break
    p_and_q[0] = p
    p_and_q[1] = q
    return 0

def lcm(a, b):
    gcd = find_Greatest_Common_Divisor(a, b)
    result = (a * b) / gcd
    return result

def choose_1_random_integer_comprime_with_lambda(_lambda):
    e = 0
    for i in range(0, 10000):
        e = random.randint(3, int(_lambda) - 1)
        if (find_Greatest_Common_Divisor(e, int(_lambda)) == 1):
            break
    return e

def find_modular_multiplicative_inverse_of_e(e, _lambda):
    old_r, old_s, old_t = extended_gcd(e, _lambda)
    return old_s % _lambda

def generate_keys(publicKey, privateKey, P, Q):
    p_and_q = [0, 0]
    if (P != 0 and Q != 0):
        p_and_q[0] = P
        p_and_q[1] = Q
    else:
        choose_2_random_large_prime_numbers(p_and_q)
    n = p_and_q[0] * p_and_q[1]
    _lambda = lcm(p_and_q[0] - 1, p_and_q[1] - 1)
    e = choose_1_random_integer_comprime_with_lambda(_lambda)
    d = find_modular_multiplicative_inverse_of_e(e, _lambda)

    publicKey[0] = e
    publicKey[1] = n
    privateKey[0] = int(d)
    privateKey[1] = n
    return 0

def encrypt(publicKey, messageInInt, cipherInInt):
    for i in range(len(messageInInt)):
        cipherInInt.append(pow(messageInInt[i], publicKey[0]) % publicKey[1])
    return 0

def decrypt(privateKey, cipher, messageInInt):
    start = 0
    character = 0
    for i in range(1, len(cipher) + 1):
        character = pow(int(cipher[start:i], 16), privateKey[0]) % privateKey[1]
        if (32 <= character <= 126):
            messageInInt.append(character)
            start = i
    return 0

def decrypt_symmetric_key(privateKey, cipher, sKeyInInt):
    start = 0
    character = 0
    for i in range(1, len(cipher) + 1):
        character = pow(int(cipher[start:i], 16), privateKey[0]) % privateKey[1]
        if (32 <= character <= 126):
            sKeyInInt.append(character)
        if (len(sKeyInInt) >= 9):
            break
        if (32 <= character <= 126):
            start = i
    return cipher[start:]
