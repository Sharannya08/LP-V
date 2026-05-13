p = 3
q = 11

n = p * q

phi = (p - 1) * (q - 1)

e = 7

d = 3

msg = 5

cipher = (msg ** e) % n

plain = (cipher ** d) % n

print("Original Message :", msg)
print("Encrypted Message :", cipher)
print("Decrypted Message :", plain)