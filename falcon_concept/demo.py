"""Refactored toy Falcon-like demo module.

This file contains the same pedagogical demo as the top-level script
but organized as an importable module with a `main()` entry point.
"""
import hashlib
import secrets

# Small toy parameters (for demonstration only)
q = 2**15 - 19
n = 4

# helper vector operations
def vec_add(a, b):
    return [(x + y) % q for x, y in zip(a, b)]


def vec_sub(a, b):
    return [(x - y) % q for x, y in zip(a, b)]


def scalar_mul_vec(s, v):
    return [(s * x) % q for x in v]


def mat_vec_mul(A, v):
    # A: n x n matrix, v: length-n vector
    return [sum((A[i][j] * v[j]) for j in range(n)) % q for i in range(n)]


# Hash message + u vector
def hash_to_challenge(message: bytes, u_vec):
    h = hashlib.sha256()
    h.update(message)
    for xi in u_vec:
        h.update(xi.to_bytes(2, 'little', signed=False))
    digest = h.digest()
    return int.from_bytes(digest, 'little') % q


def sample_short_vector():
    # values between -2 and 2
    return [secrets.choice(range(-2, 3)) for _ in range(n)]


# Key generation: pick random matrix A, secret s short, error e short; public t = A*s + e
def keygen():
    A = [[secrets.randbelow(q) for _ in range(n)] for _ in range(n)]
    s = sample_short_vector()
    e = sample_short_vector()
    t = vec_add(mat_vec_mul(A, s), e)
    return (A, t), s  # public key (A,t), secret key s


# Sign
def sign(message: bytes, sk_s, pub_A):
    r = sample_short_vector()
    u = mat_vec_mul(pub_A, r)
    c = hash_to_challenge(message, u)
    # compute c*s (scalar times vector) but we treat c mod q
    cs = scalar_mul_vec(c, sk_s)
    z = vec_add(r, cs)
    return {'z': z, 'c': c}


# Verify
def verify(message: bytes, signature, pub_A, pub_t):
    z = signature['z']
    c = signature['c']
    Az = mat_vec_mul(pub_A, z)
    ct = scalar_mul_vec(c, pub_t)
    u_prime = vec_sub(Az, ct)
    c2 = hash_to_challenge(message, u_prime)
    return c2 == c, u_prime


def main():
    print("Küçük Falcon-benzeri imza demosu (GÜVENLİ DEĞİL)")
    (A, t), s = keygen()

    print('\nParametreler:')
    print(f'  q = {q}, n = {n}')
    print('\nOluşturulan anahtarlar:')
    print(f'  Public t = {t}')
    print(f'  Secret s = {s} (gizli kalmalı!)')

    message = b"BST"
    print('\nİmzalanacak mesaj:', message)

    sig = sign(message, s, A)
    print('\nİmza:')
    print(f"  z = {sig['z']}")
    print(f"  c = {sig['c']}")

    ok, u_prime = verify(message, sig, A, t)
    print('\nDoğrulama:')
    print("  Hesaplanan u' =", u_prime)
    print('  İmza geçerli mi?' , ok)

    print('\nAçıklama (kısa):')
    print('  - Açık anahtar (public key) `(A, t)` şeklindedir ve `t = A*s + e`.')
    print('    Gizli anahtar `s` dir.')
    print('  - İmzalama: rastgele kısa bir `r` seçilir ve `u = A*r` hesaplanır.')
    print('    Ardından challenge `c = H(message || u)` hesaplanır. İmza `z = r + c*s` dir.')
    print('  - Doğrulayıcı `A*z - c*t = A*(r + c*s) - c*(A*s + e) = A*r - c*e` hesaplar.')
    print('    `e` küçük olduğunda doğrulayıcının `u\'` değeri `A*r` değerine yakındır,')
    print('    ve `H(message || u\')` aynı `c` değerini vermelidir (geçerliyse).')
    print('\nÖnemli: Bu oyuncak şema birçok güvenlik/doğruluk unsurunu atlar:')
    print('  - Parametreler ve örnekleme güvenli değil (çok küçük n ve aralıklar).')
    print('  - Gerçek şemalarda reddetme/sampling ve norm kontrolleri gerekir.')
    print('  - Bu kodu gerçek kriptografik amaçlar için kullanmayın.')

    # Show expected result explicitly for user clarity
    print('\nBeklenen sonuç:')
    print("  - 'İmza geçerli mi? True' (bu oyuncak örnekte çoğu zaman) ")
    print('  - Yazdırılan `z` ve `c` imza bileşenleridir, inceleyebilirsiniz.')


if __name__ == '__main__':
    main()
