def permute(bits, order):
    return [bits[i - 1] for i in order]

def shift_left(bits, shifts):
    return bits[shifts:] + bits[:shifts]

def xor(a, b):
    return [x ^ y for x, y in zip(a, b)]

def sbox(box, bits):
    row = bits[0] * 2 + bits[3]
    col = bits[1] * 2 + bits[2]
    val = box[row][col]
    return [val // 2, val % 2]

def fk(left, right, key):
    EP = [4, 1, 2, 3, 2, 3, 4, 1]
    P4 = [2, 4, 3, 1]
    S0 = [[1,0,3,2], [3,2,1,0], [0,2,1,3], [3,1,3,2]]
    S1 = [[0,1,2,3], [2,0,1,3], [3,0,1,0], [2,1,0,3]]

    expanded = permute(right, EP)
    xored = xor(expanded, key)
    
    s0 = sbox(S0, xored[:4])
    s1 = sbox(S1, xored[4:])
    
    p4 = permute(s0 + s1, P4)
    return xor(left, p4) + right

def main():
    key = [1, 0, 1, 0, 0, 0, 0, 0, 1, 0]
    plaintext = [1, 0, 0, 1, 0, 1, 1, 1]

    P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
    P8  = [6, 3, 7, 4, 8, 5, 10, 9]
    IP  = [2, 6, 3, 1, 4, 8, 5, 7]
    IP_inv = [4, 1, 3, 5, 7, 2, 8, 6]

    # Key Generation
    key = permute(key, P10)
    l, r = key[:5], key[5:]
    l, r = shift_left(l, 1), shift_left(r, 1)
    K1 = permute(l + r, P8)
    l, r = shift_left(l, 2), shift_left(r, 2)
    K2 = permute(l + r, P8)

    # Encryption
    ip = permute(plaintext, IP)
    step1 = fk(ip[:4], ip[4:], K1)
    swapped = step1[4:] + step1[:4]
    step2 = fk(swapped[:4], swapped[4:], K2)
    cipher = permute(step2, IP_inv)

    print("Ciphertext: " + "".join(map(str, cipher)))

if __name__ == "__main__":
    main()