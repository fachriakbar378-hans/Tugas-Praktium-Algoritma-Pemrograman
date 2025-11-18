# Latihan

# a. Luas persegi panjang
def luas_PL(panjang, lebar):
    return panjang * lebar

# b. Volume balok
def Volume_BL(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

# c. Luas lingkaran
def Luas_L(rusuk):
    return 3.14 * (rusuk ** 2)

# d. Volume bola
def Volume_B(rusuk):
    return 4/3 * 3.14 * (rusuk ** 3)


# Test
print("Luas persegi panjang :", luas_PL(5, 10))
print("Volume balok         :", Volume_BL(5, 10, 15))
print("Luas lingkaran       :", Luas_L(5))
print("Volume bola          :", Volume_B(5))
