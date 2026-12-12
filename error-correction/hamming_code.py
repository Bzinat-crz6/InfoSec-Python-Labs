def calculate_parity(bits, positions):
    # positions — контрольді биттер тексеретін разрядтар (1-ден бастап)
    parity = 0
    for pos in positions:
        parity ^= bits[pos - 1]  # XOR арқылы қосу (модуль 2)
    return parity

# Ақпараттық биттер (мысалы 8 бит)
data = [1, 0, 1, 0, 1, 0, 1, 0]  # D1..D8

# n = 12, C1, C2, C3, C4 позициялары = 1,2,4,8
hamming_code = [0] * 12

# Ақпараттық биттерді орналастыру
data_positions = [3, 5, 6, 7, 9, 10, 11, 12]
for i, pos in enumerate(data_positions):
    hamming_code[pos - 1] = data[i]

# Контрольдік биттерді есептеу
hamming_code[0] = calculate_parity(hamming_code, [1, 3, 5, 7, 9, 11])  # C1
hamming_code[1] = calculate_parity(hamming_code, [2, 3, 6, 7, 10, 11])  # C2
hamming_code[3] = calculate_parity(hamming_code, [4, 5, 6, 7, 12])       # C3
hamming_code[7] = calculate_parity(hamming_code, [8, 9, 10, 11, 12])     # C4

print("Хэмминг коды:", hamming_code)

# Мысалы, қате енгізу (7-ші бит)
hamming_code[6] ^= 1
print("Қате код:", hamming_code)

# Қателерді тексеру
c1 = calculate_parity(hamming_code, [1, 3, 5, 7, 9, 11])
c2 = calculate_parity(hamming_code, [2, 3, 6, 7, 10, 11])
c3 = calculate_parity(hamming_code, [4, 5, 6, 7, 12])
c4 = calculate_parity(hamming_code, [8, 9, 10, 11, 12])

# Қате позициясын табу
error_position = c4*8 + c3*4 + c2*2 + c1*1
print("Қате позициясы:", error_position)

# Қатені түзету
if error_position != 0:
    hamming_code[error_position - 1] ^= 1

print("Дұрыс код:", hamming_code)
