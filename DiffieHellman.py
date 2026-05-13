def power(base, exp, mod):
    """Computes (base^exp) % mod."""
    return pow(base, exp, mod)

def main():
    p = 23  # Prime number
    g = 5   # Primitive root (generator)

    a = 6   # Alice's private key
    b = 15  # Bob's private key

    # Calculate public keys
    A = power(g, a, p)
    B = power(g, b, p)

    # Calculate shared secret keys
    key_a = power(B, a, p)
    key_b = power(A, b, p)

    print(f"Public key of Alice: {A}")
    print(f"Public key of Bob: {B}")
    print(f"Shared key (Alice): {key_a}")
    print(f"Shared key (Bob): {key_b}")

if __name__ == "__main__":
    main()