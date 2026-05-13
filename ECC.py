class Point:
    def __init__(self, x, y, infinity=False):
        self.x = x
        self.y = y
        self.infinity = infinity

def mod_inverse(a, p):
    """Finds the modular multiplicative inverse of a modulo p."""
    a = (a % p + p) % p
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    return -1

def add_points(P, Q, a, p):
    """Performs point addition on an elliptic curve."""
    if P.infinity: return Q
    if Q.infinity: return P

    if P.x == Q.x and P.y == Q.y:
        num = (3 * P.x * P.x + a) % p
        den = mod_inverse(2 * P.y, p)
        lmbda = (num * den) % p
    else:
        num = (Q.y - P.y + p) % p
        den = mod_inverse(Q.x - P.x + p, p)
        lmbda = (num * den) % p

    xr = (lmbda * lmbda - P.x - Q.x) % p
    yr = (lmbda * (P.x - xr) - P.y) % p

    return Point(xr % p, yr % p, False)

def multiply_point(P, d, a, p):
    """Performs scalar multiplication (d * P)."""
    R = Point(0, 0, True)
    for _ in range(d):
        R = add_points(R, P, a, p)
    return R

def main():
    a, b, p = 2, 3, 97
    G = Point(3, 6, False)
    d = 5
    Q = multiply_point(G, d, a, p)
    print(f"Public Key Q = ({Q.x}, {Q.y})")

if __name__ == "__main__":
    main()