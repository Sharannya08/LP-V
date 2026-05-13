sbox = [9, 4, 10, 11, 13, 1, 8, 5, 6, 2, 0, 3, 12, 14, 15, 7]

def sub_nib(val):
    return (sbox[(val >> 4) & 0xF] << 4) | sbox[val & 0xF]

def rot_nib(val):
    return ((val << 4) | (val >> 4)) & 0xFF

def add_round_key(state, key):
    return state ^ key

def shift_rows(s):
    s0 = (s >> 12) & 0xF
    s1 = (s >> 8) & 0xF
    s2 = (s >> 4) & 0xF
    s3 = s & 0xF
    return (s0 << 12) | (s1 << 8) | (s3 << 4) | s2

def mix_columns(s):
    s0, s1, s2, s3 = (s >> 12) & 0xF, (s >> 8) & 0xF, (s >> 4) & 0xF, s & 0xF
    # Simplified MixColumns logic from the provided Java code
    t0, t1, t2, t3 = s0 ^ s2, s1 ^ s3, s2 ^ s0, s3 ^ s1
    return (t0 << 12) | (t1 << 8) | (t2 << 4) | t3

def key_expansion(key):
    w0 = (key >> 8) & 0xFF
    w1 = key & 0xFF
    w2 = w0 ^ 0x80 ^ sub_nib(rot_nib(w1))
    w3 = w2 ^ w1
    w4 = w2 ^ 0x30 ^ sub_nib(rot_nib(w3))
    w5 = w4 ^ w3
    return [(w0 << 8) | w1, (w2 << 8) | w3, (w4 << 8) | w5]

def encrypt(plaintext, key):
    keys = key_expansion(key)
    state = add_round_key(plaintext, keys[0])

    # Round 1
    state = sub_nib(state)
    state = shift_rows(state)
    state = mix_columns(state)
    state = add_round_key(state, keys[1])

    # Round 2
    state = sub_nib(state)
    state = shift_rows(state)
    state = add_round_key(state, keys[2])
    return state

def main():
    plaintext = 0b1101011100101000
    key = 0b0100101011110101
    cipher = encrypt(plaintext, key)
    print(f"Ciphertext: {bin(cipher)[2:].zfill(16)}")

if __name__ == "__main__":
    main()