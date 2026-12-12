import string
# ===== Бастапқы сөздер =====
w1 = "9DOLLAR0"
w2 = "Cheby"
w3 = "Homework"

alphabet = string.ascii_uppercase

# ===== Келесі әріпті табу =====
def next_letter(c):
    c = c.upper()
    if c == 'Z':
        return 'A'
    index = alphabet.index(c)
    return alphabet[index + 1]

# ===== Алдыңғы әріпті табу =====
def prev_letter(c):
    c = c.upper()
    if c == 'A':
        return 'Z'
    index = alphabet.index(c)
    return alphabet[index - 1]

# 1-СИМВОЛ
# w1 ішінен бірінші әріпті табамыз
first_letter = ""
for ch in w1:
    if ch.isalpha():
        first_letter = ch
        break

c1 = next_letter(first_letter)


# 2-СИМВОЛ
# w2 үшінші символ → алдыңғы әріп
c2 = prev_letter(w2[2])


# 3-СИМВОЛ
# w1 ішіндегі тек әріптерді жинаймыз
letters_w1 = []

for ch in w1:
    if ch.isalpha():
        letters_w1.append(ch)

c3 = letters_w1[1]   # екінші әріп

# 4-СИМВОЛ
if len(w3) % 2 == 1:        # егер ұзындығы тақ болса
    c4 = next_letter(w3[3])
else:                       # егер жұп болса
    mid = len(w3)//2 - 1
    c4 = prev_letter(w3[mid])
# 5-СИМВОЛ
length_sum = len(w1) + len(w2)

pos = length_sum % 26
if pos == 0:
    pos = 26

c5 = alphabet[pos - 1]

result = c1 + c2 + c3 + c4 + c5
print("Нәтиже пароль:", result)
