import math
#--ЕУОБ--
def gcd(a,b):
    while b:
        a,b = b,a%b
    return a

#-- to find to inverse element d--

def mod_inverse(e,phi):
    for d in range(1,phi):
        if (d*e)%phi == 1:
            return d

p = 61
q = 53

n = p*q
phi = (p-1)*(q-1)

e = 17
d = mod_inverse(e, phi)

print("Ashyk kilt:", (e,n))
print("Zhabyk kilt:", (d,n))


# --- encryption ---
def encrypt(m):
    return pow(m, e, n)


def decrypt(c):
    return pow(c, d, n)

msq = 42
c = encrypt(msq)
m = decrypt(c)

print ("Shyfr:", c)
print ("Ashylgan:", m)
